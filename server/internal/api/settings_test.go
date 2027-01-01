package api

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"strings"
	"testing"
)

func TestGetSettingsMasksSecrets(t *testing.T) {
	const dashScopeKey = "sk-dashscope-super-secret-123456"
	const openAIKey = "sk-openai-super-secret-123456"
	const atlasCloudKey = "sk-atlascloud-super-secret-123456"
	const cheaperInferenceKey = "ci-cheaperinference-super-secret-123456"
	const uberLLMKey = "ull-uberllm-super-secret-123456"
	const runcrateKey = "rc_runcrate-super-secret-123456"
	const morseKey = "sk-morse-super-secret-123456"
	const atlaraKey = "atlara-super-secret-123456"
	const requestyKey = "rqsty-requesty-super-secret-123456"
	const opperKey = "opper-super-secret-123456"
	const bf16Key = "sk-bf16-super-secret-123456"
	const worldRouterKey = "sk-worldrouter-super-secret-123456"
	const hopscotchKey = "hs-hopscotch-super-secret-123456"
	const aigrowKey = "gw-aigrow-super-secret-123456"
	const trustedRouterKey = "sk-tr-trustedrouter-super-secret-123456"
	const anubisRouterKey = "anubis-router-super-secret-123456"
	const haryAIKey = "sk-haryai-super-secret-123456"
	const voightKey = "vk-voight-super-secret-123456"
	const nodecodeKey = "sk-nc-nodecode-super-secret-123456"
	const aiapiNetworkKey = "aiapi-network-super-secret-123456"
	const quickSilverProKey = "sk-quicksilverpro-super-secret-123456"
	const liveKitSecret = "livekit-secret-value-123456"
	t.Setenv("DASHSCOPE_API_KEY", dashScopeKey)
	t.Setenv("OPENAI_API_KEY", openAIKey)
	t.Setenv("ATLASCLOUD_API_KEY", atlasCloudKey)
	t.Setenv("CHEAPER_INFERENCE_API_KEY", cheaperInferenceKey)
	t.Setenv("UBERLLM_API_KEY", uberLLMKey)
	t.Setenv("RUNCRATE_API_KEY", runcrateKey)
	t.Setenv("MORSE_API_KEY", morseKey)
	t.Setenv("ATLARA_API_KEY", atlaraKey)
	t.Setenv("REQUESTY_API_KEY", requestyKey)
	t.Setenv("OPPER_API_KEY", opperKey)
	t.Setenv("BF16_API_KEY", bf16Key)
	t.Setenv("WORLDROUTER_API_KEY", worldRouterKey)
	t.Setenv("HOPSCOTCH_API_KEY", hopscotchKey)
	t.Setenv("AIGROW_API_KEY", aigrowKey)
	t.Setenv("TRUSTEDROUTER_API_KEY", trustedRouterKey)
	t.Setenv("ANUBIS_ROUTER_API_KEY", anubisRouterKey)
	t.Setenv("HARYAI_API_KEY", haryAIKey)
	t.Setenv("VOIGHT_API_KEY", voightKey)
	t.Setenv("NODECODE_API_KEY", nodecodeKey)
	t.Setenv("AI_API_KEY", aiapiNetworkKey)
	t.Setenv("QUICKSILVERPRO_API_KEY", quickSilverProKey)
	t.Setenv("LIVEKIT_API_SECRET", liveKitSecret)

	r := newTestRouter()
	req := httptest.NewRequest("GET", "/api/v1/settings", nil)
	w := httptest.NewRecorder()
	r.Handler().ServeHTTP(w, req)

	if w.Code != http.StatusOK {
		t.Fatalf("expected 200, got %d", w.Code)
	}

	var resp SettingsResponse
	if err := json.NewDecoder(w.Body).Decode(&resp); err != nil {
		t.Fatalf("decode response: %v", err)
	}

	// Full secrets must never reach the browser.
	if strings.Contains(w.Body.String(), dashScopeKey) {
		t.Error("GET /settings leaked DASHSCOPE_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), openAIKey) {
		t.Error("GET /settings leaked OPENAI_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), atlasCloudKey) {
		t.Error("GET /settings leaked ATLASCLOUD_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), cheaperInferenceKey) {
		t.Error("GET /settings leaked CHEAPER_INFERENCE_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), uberLLMKey) {
		t.Error("GET /settings leaked UBERLLM_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), runcrateKey) {
		t.Error("GET /settings leaked RUNCRATE_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), morseKey) {
		t.Error("GET /settings leaked MORSE_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), atlaraKey) {
		t.Error("GET /settings leaked ATLARA_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), requestyKey) {
		t.Error("GET /settings leaked REQUESTY_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), opperKey) {
		t.Error("GET /settings leaked OPPER_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), bf16Key) {
		t.Error("GET /settings leaked BF16_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), worldRouterKey) {
		t.Error("GET /settings leaked WORLDROUTER_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), hopscotchKey) {
		t.Error("GET /settings leaked HOPSCOTCH_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), aigrowKey) {
		t.Error("GET /settings leaked AIGROW_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), trustedRouterKey) {
		t.Error("GET /settings leaked TRUSTEDROUTER_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), anubisRouterKey) {
		t.Error("GET /settings leaked ANUBIS_ROUTER_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), haryAIKey) {
		t.Error("GET /settings leaked HARYAI_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), voightKey) {
		t.Error("GET /settings leaked VOIGHT_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), nodecodeKey) {
		t.Error("GET /settings leaked NODECODE_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), aiapiNetworkKey) {
		t.Error("GET /settings leaked AI_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), quickSilverProKey) {
		t.Error("GET /settings leaked QUICKSILVERPRO_API_KEY in full")
	}
	if strings.Contains(w.Body.String(), liveKitSecret) {
		t.Error("GET /settings leaked LIVEKIT_API_SECRET in full")
	}

	// Masked values must still be present so the UI knows the key is set.
	for name, got := range map[string]string{
		"dashscope_api_key":        resp.ModelProviders.DashScopeAPIKey,
		"openai_api_key":           resp.ModelProviders.OpenAIAPIKey,
		"atlascloud_api_key":       resp.ModelProviders.AtlasCloudAPIKey,
		"cheaperinference_api_key": resp.ModelProviders.CheaperInferenceAPIKey,
		"uberllm_api_key":          resp.ModelProviders.UberLLMAPIKey,
		"runcrate_api_key":         resp.ModelProviders.RuncrateAPIKey,
		"morse_api_key":            resp.ModelProviders.MorseAPIKey,
		"atlara_api_key":           resp.ModelProviders.AtlaraAPIKey,
		"requesty_api_key":         resp.ModelProviders.RequestyAPIKey,
		"opper_api_key":            resp.ModelProviders.OpperAPIKey,
		"bf16_api_key":             resp.ModelProviders.BF16APIKey,
		"worldrouter_api_key":      resp.ModelProviders.WorldRouterAPIKey,
		"hopscotch_api_key":        resp.ModelProviders.HopscotchAPIKey,
		"aigrow_api_key":           resp.ModelProviders.AigrowAPIKey,
		"trustedrouter_api_key":    resp.ModelProviders.TrustedRouterAPIKey,
		"anubis_router_api_key":    resp.ModelProviders.AnubisRouterAPIKey,
		"haryai_api_key":           resp.ModelProviders.HaryAIAPIKey,
		"voight_api_key":           resp.ModelProviders.VoightAPIKey,
		"nodecode_api_key":         resp.ModelProviders.NodecodeAPIKey,
		"aiapi_network_api_key":    resp.ModelProviders.AIAPINetworkAPIKey,
		"quicksilverpro_api_key":   resp.ModelProviders.QuickSilverProAPIKey,
		"llm.api_key":              resp.LLM.APIKey,
		"livekit.api_secret":       resp.LiveKit.APISecret,
	} {
		if !strings.Contains(got, "****") {
			t.Errorf("%s not masked: %q", name, got)
		}
	}
}

func TestUpdateSettingsIgnoresMaskedSecrets(t *testing.T) {
	envFile, err := os.CreateTemp("", "cyberverse-env-*")
	if err != nil {
		t.Fatal(err)
	}
	envPath := envFile.Name()
	t.Cleanup(func() { os.Remove(envPath) })

	t.Setenv("DOUBAO_ACCESS_TOKEN", "real-token-value")
	r := newTestRouter()
	r.envPath = envPath

	// The browser echoes the masked value back unchanged.
	body := `{"doubao":{"access_token":"real****value"}}`
	req := httptest.NewRequest("PUT", "/api/v1/settings", strings.NewReader(body))
	w := httptest.NewRecorder()
	r.Handler().ServeHTTP(w, req)

	if w.Code != http.StatusOK {
		t.Fatalf("expected 200, got %d: %s", w.Code, w.Body.String())
	}

	// The masked value must not overwrite the real secret.
	if got := os.Getenv("DOUBAO_ACCESS_TOKEN"); got != "real-token-value" {
		t.Errorf("masked value overwrote secret: got %q", got)
	}
	envContent, _ := os.ReadFile(envPath)
	if strings.Contains(string(envContent), "real****value") {
		t.Error("masked value was persisted to .env")
	}
}

func TestUpdateSettingsWritesNewSecret(t *testing.T) {
	envFile, err := os.CreateTemp("", "cyberverse-env-*")
	if err != nil {
		t.Fatal(err)
	}
	envPath := envFile.Name()
	t.Cleanup(func() { os.Remove(envPath) })

	r := newTestRouter()
	r.envPath = envPath

	body := `{"doubao":{"access_token":"brand-new-token"}}`
	req := httptest.NewRequest("PUT", "/api/v1/settings", strings.NewReader(body))
	w := httptest.NewRecorder()
	r.Handler().ServeHTTP(w, req)

	if w.Code != http.StatusOK {
		t.Fatalf("expected 200, got %d: %s", w.Code, w.Body.String())
	}
	if got := os.Getenv("DOUBAO_ACCESS_TOKEN"); got != "brand-new-token" {
		t.Errorf("new secret not applied: got %q", got)
	}
}
