package api

import (
	"os"
	"path/filepath"
	"testing"

	"github.com/cyberverse/server/internal/config"
)

func TestConfiguredComponentsUseResolvedModelDirs(t *testing.T) {
	root := t.TempDir()
	modelDir := filepath.Join(root, "infra", "config", "tts_models")
	if err := os.MkdirAll(modelDir, 0755); err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(filepath.Join(modelDir, "qwen.yaml"), []byte(`
qwen:
  plugin_class: pkg.QwenTTS
  model: qwen-tts-test
  voice: TestVoice
`), 0644); err != nil {
		t.Fatal(err)
	}
	configDir := filepath.Join(root, "config")
	if err := os.MkdirAll(configDir, 0755); err != nil {
		t.Fatal(err)
	}
	configPath := filepath.Join(configDir, "cyberverse.yaml")
	if err := os.WriteFile(configPath, []byte("inference: {}\n"), 0644); err != nil {
		t.Fatal(err)
	}
	cfg, err := config.Load(configPath)
	if err != nil {
		t.Fatal(err)
	}
	r := &Router{configPath: configPath, cfg: cfg}

	options, err := r.configuredComponentOptions("tts")
	if err != nil {
		t.Fatal(err)
	}
	if len(options) != 1 {
		t.Fatalf("expected one tts option, got %+v", options)
	}
	if options[0].ID != "qwen" || options[0].Model != "qwen-tts-test" || !options[0].Default {
		t.Fatalf("unexpected tts option: %+v", options[0])
	}
	if voice := r.configuredTTSVoice("qwen"); voice != "TestVoice" {
		t.Fatalf("expected TestVoice, got %q", voice)
	}
}

func TestDisplayComponentNameCosyVoiceLocal(t *testing.T) {
	if got := displayComponentName("cosyvoice_local"); got != "CosyVoice (local)" {
		t.Fatalf("displayComponentName(cosyvoice_local) = %q, want CosyVoice (local)", got)
	}
}

func TestDisplayComponentNameFunASR(t *testing.T) {
	if got := displayComponentName("funasr"); got != "FunASR" {
		t.Fatalf("displayComponentName(funasr) = %q, want FunASR", got)
	}
}

func TestDisplayComponentNameAtlas(t *testing.T) {
	if got := displayComponentName("atlas"); got != "Atlas Cloud" {
		t.Fatalf("expected Atlas Cloud, got %q", got)
	}
}

func TestDisplayComponentNameCheaperInference(t *testing.T) {
	if got := displayComponentName("cheaperinference"); got != "Cheaper Inference" {
		t.Fatalf("expected Cheaper Inference, got %q", got)
	}
}

func TestDisplayComponentNameUberLLM(t *testing.T) {
	if got := displayComponentName("uberllm"); got != "MartLLM" {
		t.Fatalf("expected MartLLM, got %q", got)
	}
}

func TestDisplayComponentNameRuncrate(t *testing.T) {
	if got := displayComponentName("runcrate"); got != "Runcrate" {
		t.Fatalf("expected Runcrate, got %q", got)
	}
}

func TestDisplayComponentNameMorse(t *testing.T) {
	if got := displayComponentName("morse"); got != "Morse" {
		t.Fatalf("expected Morse, got %q", got)
	}
}

func TestDisplayComponentNameAtlara(t *testing.T) {
	if got := displayComponentName("atlara"); got != "Atlara" {
		t.Fatalf("expected Atlara, got %q", got)
	}
}

func TestDisplayComponentNameRequesty(t *testing.T) {
	if got := displayComponentName("requesty"); got != "Requesty" {
		t.Fatalf("expected Requesty, got %q", got)
	}
}

func TestDisplayComponentNameOpper(t *testing.T) {
	if got := displayComponentName("opper"); got != "Opper" {
		t.Fatalf("expected Opper, got %q", got)
	}
}

func TestDisplayComponentNameBF16(t *testing.T) {
	if got := displayComponentName("bf16"); got != "bf16.ai" {
		t.Fatalf("expected bf16.ai, got %q", got)
	}
}

func TestDisplayComponentNameWorldRouter(t *testing.T) {
	if got := displayComponentName("worldrouter"); got != "WorldRouter" {
		t.Fatalf("expected WorldRouter, got %q", got)
	}
}

func TestDisplayComponentNameHopscotch(t *testing.T) {
	if got := displayComponentName("hopscotch"); got != "Hopscotch" {
		t.Fatalf("expected Hopscotch, got %q", got)
	}
}

func TestDisplayComponentNameAIGROW(t *testing.T) {
	if got := displayComponentName("aigrow"); got != "AIGROW" {
		t.Fatalf("expected AIGROW, got %q", got)
	}
}

func TestDisplayComponentNameTrustedRouter(t *testing.T) {
	if got := displayComponentName("trustedrouter"); got != "TrustedRouter" {
		t.Fatalf("expected TrustedRouter, got %q", got)
	}
}

func TestDisplayComponentNameAnubisRouter(t *testing.T) {
	if got := displayComponentName("anubisrouter"); got != "Anubis Router" {
		t.Fatalf("expected Anubis Router, got %q", got)
	}
}

func TestDisplayComponentNameHaryAI(t *testing.T) {
	if got := displayComponentName("haryai"); got != "HaryAI" {
		t.Fatalf("expected HaryAI, got %q", got)
	}
}

func TestDisplayComponentNameVoight(t *testing.T) {
	if got := displayComponentName("voight"); got != "Voight" {
		t.Fatalf("expected Voight, got %q", got)
	}
}

func TestDisplayComponentNameNodecode(t *testing.T) {
	if got := displayComponentName("nodecode"); got != "Nodecode" {
		t.Fatalf("expected Nodecode, got %q", got)
	}
}

func TestDisplayComponentNameAIAPINetwork(t *testing.T) {
	if got := displayComponentName("aiapi-network"); got != "AI API (aiapi.network)" {
		t.Fatalf("expected AI API (aiapi.network), got %q", got)
	}
}

func TestDisplayComponentNameQuickSilverPro(t *testing.T) {
	if got := displayComponentName("quicksilverpro"); got != "QuickSilver Pro" {
		t.Fatalf("expected QuickSilver Pro, got %q", got)
	}
}
