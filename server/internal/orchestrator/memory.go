package orchestrator

import (
	"context"
	"crypto/sha256"
	"fmt"
	"log"
	"strings"
	"sync"
	"time"

	"github.com/cyberverse/server/internal/kanshan"
	"github.com/cyberverse/server/internal/pb"
)

type sessionMemory struct {
	client    pb.MemoryServiceClient
	namespace string
	timeout   time.Duration
	profile   *profileLoad

	mu       sync.Mutex
	lastTurn uint64
	pending  []*pb.MemoryTurn
}

// Session identity comes from the server. Never use a model argument or expose an owner cookie.
func (o *Orchestrator) memoryFor(s *Session) *sessionMemory {
	cfg := o.pipelineCfg.Memory
	if !cfg.Enabled || (cfg.Provider != "" && cfg.Provider != "supermemory") {
		return nil
	}
	s.memoryOnce.Do(func() {
		client, ok := o.inference.(interface{ MemoryService() pb.MemoryServiceClient })
		character, owner := strings.TrimSpace(s.CharacterID), strings.TrimSpace(s.OwnerIDSnapshot())
		if !ok || character == "" || (owner == "" && (!cfg.AllowSharedCharacter || character == kanshan.CharacterID)) {
			return
		}
		scope := fmt.Sprintf("%d:%s%s", len(character), character, owner)
		m := &sessionMemory{
			client:    client.MemoryService(),
			namespace: fmt.Sprintf("cv_%x", sha256.Sum256([]byte(scope))),
			timeout:   time.Duration(cfg.TimeoutMS) * time.Millisecond,
		}
		if m.timeout <= 0 {
			m.timeout = 3 * time.Second
		}
		s.memory = m
	})
	return s.memory
}

type profileLoad struct {
	done   chan struct{}
	result *pb.MemoryContext
}

// Share an in-flight lookup across callers. Only successful results, including
// an empty profile, stay cached for the session.
func (m *sessionMemory) startProfile() *profileLoad {
	m.mu.Lock()
	defer m.mu.Unlock()
	if m.profile != nil {
		return m.profile
	}
	load := &profileLoad{done: make(chan struct{})}
	m.profile = load
	go func() {
		ctx, cancel := context.WithTimeout(context.Background(), m.timeout)
		defer cancel()
		resp, err := m.client.Profile(ctx, &pb.MemoryProfileRequest{Namespace: m.namespace})
		if err != nil {
			log.Print("Memory profile unavailable")
			m.mu.Lock()
			m.profile = nil
			m.mu.Unlock()
		} else {
			load.result = resp
		}
		close(load.done)
	}()
	return load
}

func (load *profileLoad) wait(ctx context.Context) *pb.MemoryContext {
	select {
	case <-load.done:
		return load.result
	case <-ctx.Done():
		return nil
	}
}

func appendMemory(prompt, text string) string {
	if text == "" {
		return prompt
	}
	return strings.TrimSpace(prompt + "\n\n" + text)
}

// Start alongside character knowledge search. A missing memory backend must not block RAG.
func (m *sessionMemory) recall(ctx context.Context, query string) <-chan string {
	result := make(chan string, 1)
	go func() {
		defer close(result)
		ctx, cancel := context.WithTimeout(ctx, m.timeout)
		defer cancel()
		resp, err := m.client.Recall(ctx, &pb.MemoryRecallRequest{Namespace: m.namespace, Query: query})
		if err != nil {
			log.Print("Memory recall unavailable")
			return
		}
		result <- resp.GetText()
	}()
	return result
}

func (o *Orchestrator) rememberTurn(s *Session, seq uint64, answer string) {
	m := o.memoryFor(s)
	if m == nil || seq == 0 || strings.TrimSpace(answer) == "" {
		return
	}
	s.mu.RLock()
	var user string
	for i := len(s.History) - 1; i >= 0; i-- {
		if msg := s.History[i]; msg.TurnSeq == seq && msg.Role == "user" {
			user = msg.Content
			break
		}
	}
	s.mu.RUnlock()
	if strings.TrimSpace(user) == "" {
		return
	}

	m.mu.Lock()
	defer m.mu.Unlock()
	if seq <= m.lastTurn {
		return
	}
	m.lastTurn = seq
	if len(m.pending) >= 16 {
		log.Print("Memory write queue full, skipping turn")
		return
	}
	m.pending = append(m.pending, &pb.MemoryTurn{Namespace: m.namespace, SessionId: s.ID, UserMessage: user, AssistantMessage: answer})
	if len(m.pending) == 1 {
		go m.drain()
	}
}

// Serialize appends per conversation without delaying playback or replaying ambiguous failures.
func (m *sessionMemory) drain() {
	m.mu.Lock()
	defer m.mu.Unlock()
	for len(m.pending) > 0 {
		turn := m.pending[0]
		m.mu.Unlock()
		ctx, cancel := context.WithTimeout(context.Background(), 10*time.Second)
		_, err := m.client.Ingest(ctx, turn)
		cancel()
		if err != nil {
			log.Print("Memory write unavailable")
		}
		m.mu.Lock()
		m.pending[0] = nil
		m.pending = m.pending[1:]
	}
}
