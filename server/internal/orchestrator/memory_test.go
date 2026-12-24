package orchestrator

import (
	"context"
	"strings"
	"sync/atomic"
	"testing"
	"time"

	"github.com/cyberverse/server/internal/config"
	"github.com/cyberverse/server/internal/inference"
	"github.com/cyberverse/server/internal/kanshan"
	"github.com/cyberverse/server/internal/pb"
	"github.com/cyberverse/server/internal/ws"
	"google.golang.org/grpc"
)

type memoryInference struct {
	*voiceRecordingInferenceStub
	client    pb.MemoryServiceClient
	profiles  atomic.Int32
	profileFn func(context.Context) (*pb.MemoryContext, error)
	turns     chan *pb.MemoryTurn
	prompt    string
	partial   bool
}

func (f *memoryInference) MemoryService() pb.MemoryServiceClient { return f.client }

func (f *memoryInference) Profile(ctx context.Context, _ *pb.MemoryProfileRequest, _ ...grpc.CallOption) (*pb.MemoryContext, error) {
	f.profiles.Add(1)
	if f.profileFn != nil {
		return f.profileFn(ctx)
	}
	return &pb.MemoryContext{Text: "likes tea"}, nil
}
func (f *memoryInference) Recall(_ context.Context, r *pb.MemoryRecallRequest, _ ...grpc.CallOption) (*pb.MemoryContext, error) {
	return &pb.MemoryContext{Text: "remembered " + r.Query}, nil
}
func (f *memoryInference) Ingest(_ context.Context, r *pb.MemoryTurn, _ ...grpc.CallOption) (*pb.MemoryReceipt, error) {
	f.turns <- r
	return &pb.MemoryReceipt{SourceId: r.SessionId}, nil
}
func (f *memoryInference) GenerateLLMStream(_ context.Context, _ string, messages []inference.ChatMessage, _ inference.LLMConfig) (<-chan *pb.LLMChunk, <-chan error) {
	f.prompt = messages[0].Content
	ch := make(chan *pb.LLMChunk, 1)
	ch <- &pb.LLMChunk{Token: "Green tea.", IsFinal: !f.partial}
	close(ch)
	return ch, nil
}

func memoryOrchestrator() (*Orchestrator, *memoryInference) {
	f := &memoryInference{voiceRecordingInferenceStub: newVoiceRecordingInferenceStub(), turns: make(chan *pb.MemoryTurn, 8)}
	f.client = f
	disabled := false
	o := New(f, ws.NewHub(), NewSessionManager(4), nil, nil, config.PipelineConfig{Memory: config.MemoryConfig{Enabled: true}, AvatarEnabled: &disabled})
	return o, f
}

func TestMemoryIdentityAndProfile(t *testing.T) {
	o, f := memoryOrchestrator()
	voice := func(s *Session) inference.VoiceLLMSessionConfig { return o.buildVoiceLLMSessionConfig(s, s.ID) }
	if voice(NewSession("a", ModeOmni, "coach")).MemoryNamespace != "" {
		t.Fatal("shared memory enabled without permission")
	}
	o.pipelineCfg.Memory.AllowSharedCharacter = true
	if voice(NewSession("b", ModeOmni, kanshan.CharacterID)).MemoryNamespace != "" {
		t.Fatal("missing owner fell back to a shared profile")
	}
	s := NewSession("c", ModeOmni, "coach")
	s.SetOwnerID("alice")
	first := voice(s)
	if !strings.Contains(first.SystemPrompt, "likes tea") || voice(s).SystemPrompt != first.SystemPrompt || f.profiles.Load() != 1 {
		t.Fatal("voice reconnect did not reuse session profile")
	}
	if first.MemoryNamespace == "" || strings.Contains(first.MemoryNamespace, "alice") {
		t.Fatal("invalid namespace")
	}
	for _, tc := range []struct {
		character, owner string
		same             bool
	}{{"coach", "alice", true}, {"coach", "bob", false}, {"tutor", "alice", false}, {"coach", "", false}} {
		next := NewSession("next", ModeOmni, tc.character)
		next.SetOwnerID(tc.owner)
		ns := voice(next).MemoryNamespace
		if ns == "" || (ns == first.MemoryNamespace) != tc.same {
			t.Fatalf("scope mismatch for %v", tc)
		}
	}
	o.pipelineCfg.Memory.Enabled = false
	if voice(s).MemoryNamespace != "" {
		t.Fatal("disabled provider still active")
	}
}

func TestStandardMemoryRetriesProfileAfterTimeout(t *testing.T) {
	o, f := memoryOrchestrator()
	s := NewSession("session", ModeStandard, "coach")
	s.SetOwnerID("alice")
	f.profileFn = func(ctx context.Context) (*pb.MemoryContext, error) {
		if f.profiles.Load() == 1 {
			return nil, context.DeadlineExceeded
		}
		return &pb.MemoryContext{Text: "likes tea"}, nil
	}
	for i := 0; i < 3; i++ {
		seq := s.MarkTurnStarted()
		s.AddMessage(ChatMessage{TurnSeq: seq, Role: "user", Content: "drink?"})
		o.runStandardPipeline(context.Background(), s, s.ID, s.MarkPipelineRunning(), seq)
		if strings.Contains(f.prompt, "likes tea") != (i > 0) || !strings.Contains(f.prompt, "remembered drink?") {
			t.Fatalf("turn %d: %s", i+1, f.prompt)
		}
	}
	if f.profiles.Load() != 2 {
		t.Fatalf("expected one retry, got %d attempts", f.profiles.Load())
	}
}

func TestVoiceProfileTimeoutThenEmptySuccess(t *testing.T) {
	o, f := memoryOrchestrator()
	o.pipelineCfg.Memory.TimeoutMS = 10
	s := NewSession("session", ModeOmni, "coach")
	s.SetOwnerID("alice")
	f.profileFn = func(ctx context.Context) (*pb.MemoryContext, error) {
		if f.profiles.Load() == 1 {
			<-ctx.Done()
			return nil, ctx.Err()
		}
		return &pb.MemoryContext{}, nil
	}
	for i := 0; i < 3; i++ {
		cfg := o.buildVoiceLLMSessionConfig(s, s.ID)
		if cfg.ProfilePending != (i == 0) {
			t.Fatalf("unexpected profile status on stream %d", i+1)
		}
	}
	if f.profiles.Load() != 2 {
		t.Fatal("empty profile should be cached after a successful retry")
	}
}

func TestStandardMemoryOnlyWritesFinishedTurns(t *testing.T) {
	o, f := memoryOrchestrator()
	s := NewSession("session", ModeStandard, "coach")
	s.SetOwnerID("alice")
	for _, question := range []string{"partial", "favorite drink?", "which kind?"} {
		f.partial = question == "partial"
		seq := s.MarkTurnStarted()
		s.AddMessage(ChatMessage{TurnSeq: seq, Role: "user", Content: question})
		o.runStandardPipeline(context.Background(), s, s.ID, s.MarkPipelineRunning(), seq)
		if !strings.Contains(f.prompt, "likes tea") || !strings.Contains(f.prompt, "remembered "+question) {
			t.Fatal(f.prompt)
		}
		if !f.partial {
			o.rememberTurn(s, seq, "duplicate completion")
		}
	}
	for _, user := range []string{"favorite drink?", "which kind?"} {
		select {
		case turn := <-f.turns:
			if turn.UserMessage != user || turn.AssistantMessage != "Green tea." || turn.SessionId != s.ID || turn.Namespace != o.memoryFor(s).namespace {
				t.Fatal(turn)
			}
		case <-time.After(time.Second):
			t.Fatal("missing completed turn")
		}
	}
	if f.profiles.Load() != 1 {
		t.Fatal("profile fetched per turn")
	}
}

func TestVoiceMemoryExcludesInterruptedReplies(t *testing.T) {
	o, f := memoryOrchestrator()
	s := NewSession("session", ModeOmni, "coach")
	s.SetOwnerID("alice")
	f.outputs <- &pb.VoiceLLMOutput{UserTranscript: "first", QuestionId: "q1", ReplyId: "r1"}
	f.outputs <- &pb.VoiceLLMOutput{Transcript: "partial", QuestionId: "q1", ReplyId: "r1"}
	f.outputs <- &pb.VoiceLLMOutput{UserTranscript: "second", QuestionId: "q2", ReplyId: "r2"}
	f.outputs <- &pb.VoiceLLMOutput{Transcript: "late", QuestionId: "q1", ReplyId: "r1", IsFinal: true}
	f.outputs <- &pb.VoiceLLMOutput{Transcript: "finished", QuestionId: "q2", ReplyId: "r2", IsFinal: true}
	close(f.outputs)
	close(f.errs)
	o.runVoiceLLMPipeline(context.Background(), s, s.ID, nil, s.MarkPipelineRunning(), 0)
	select {
	case turn := <-f.turns:
		if turn.UserMessage != "second" || turn.AssistantMessage != "finished" {
			t.Fatal(turn)
		}
	case <-time.After(time.Second):
		t.Fatal("no voice write")
	}
}
