<h1 align="center">CyberVerse</h1>
<p align="center"><em>CyberVerse is an open-source <strong>real-time digital-human Agent framework</strong>. It uses WebRTC, persona memory, tools, RAG, and optional digital-human video capabilities to help you build AI agents centered on voice interaction.</em></p>

<p align="center">
  <a href="README.md"><strong>English</strong></a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-GPL%20v3-blue.svg" alt="License: GPL v3"/></a>
  <a href="https://github.com/dsd2077/CyberVerse/pulls"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs Welcome"/></a>
  <a href="https://deepwiki.com/dsd2077/CyberVerse"><img src="https://deepwiki.com/badge.svg" alt="Ask DeepWiki" /></a>
  <a href="https://x.com/dsd2077"><img src="https://img.shields.io/badge/@dsd2077-black?logo=x&logoColor=white" alt="X" /></a>
</p>

<p align="center">
  <a href="docs/assets/logo.png"><img src="docs/assets/logo.png" alt="CyberVerse logo" width="100%"/></a>
</p>

## Sponsor

<details open>
<summary>Click to collapse</summary>

<table>
<tr>
<td width="180"><a href="https://passport.compshare.cn/register?referral_code=IBmJcGPVu1RF78dMihkQCX"><img src="https://www.compshare.cn/logo-compshare.png" alt="Compshare" width="150"></a></td>
<td>Thanks to Compshare (优云智算) for sponsoring CyberVerse! Compshare is UCloud's AI cloud platform, offering on-demand GPU rental and model API services. <strong>Its core GPU rental service provides rapidly provisioned GPU instances with usage-based billing for model, algorithm, and application development.</strong> Compshare also provides one-stop access to domestic and international models, with support for Claude Code, Codex, and direct API use. <a href="https://passport.compshare.cn/register?referral_code=IBmJcGPVu1RF78dMihkQCX">Register through this invitation link</a>.</td>
</tr>
<tr>
<td width="180" align="center"><a href="https://www.vidu.cn/vidu-stream"><img src="docs/assets/vidu-s.svg" alt="Vidu S" width="150"></a></td>
<td>Thanks to <a href="https://www.vidu.cn/vidu-stream">Vidu S</a> for sponsoring CyberVerse! The Vidu S family of models supports real-time avatar interaction and video editing. <strong>Vidu S can turn a single image into a talking avatar whose lip movements, facial expressions, and gestures follow its speech.</strong> In CyberVerse, you can define your character’s personality, choose a voice, and talk to them in real time through Vidu’s cloud API without a local GPU.</td>
</tr>
</table>

</details>

---

### One Photo. A Living Digital Human.

> Ever dreamed of having your own J.A.R.V.I.S. — an AI that truly sees you, hears you, and talks back in real time?
>
> Want to see someone you've lost again, hear their voice, watch them smile at you?
>
> Or maybe there's a character you've always wished you could bring to life?
>
> **Just one photo. CyberVerse makes them alive.**

## What is a Digital-Human Agent?

<p align="center">
  <a href="docs/assets/digital-human-agent.jpeg"><img src="docs/assets/digital-human-agent.jpeg" alt="CyberVerse digital-human Agent" width="100%"/></a>
</p>

## Demo
<p align="center"><em>The following characters are demo examples only. They are not bundled with CyberVerse and are not provided for commercial use.</em></p>

<p align="center">
  <a href="docs/assets/character1.png"><img src="docs/assets/character1.png" alt="CyberVerse character selection gallery" width="100%"/></a>
</p>

<p align="center">
  <a href="docs/assets/character2.png"><img src="docs/assets/character2.png" alt="CyberVerse character gallery examples" width="100%"/></a>
</p>

<div align="center">

| [![](docs/assets/爱丽丝.mov.png)](https://youtu.be/Lk88sew2x4o) | [![](docs/assets/丽娜.mov.png)](https://youtu.be/8jdQ3ThcwgA) |
|:---:|:---:|
| [**Alice — watch on YouTube**](https://youtu.be/Lk88sew2x4o) | [**Lina — watch on YouTube**](https://youtu.be/8jdQ3ThcwgA) |

| [![](docs/assets/小龙女.mov.png)](https://youtu.be/WjEHUYZx5Gs) |
|:---:|
| [**Xiaolongnü — watch on YouTube**](https://youtu.be/WjEHUYZx5Gs) |

</div>

## Features

### Realtime Digital Human Video Interaction

With just one photo, you can create a digital human ready for real-time video conversation. Users can interact as naturally as a video call with a real person, interrupting or speaking over the digital human at any time for a full-duplex realtime experience.

CyberVerse integrates the local FlashHead and LiveAct digital-human models, and supports cloud digital-human offerings such as Baidu Xiling and Xunfei Digital Human, covering a strong set of current open-source and commercial digital-human options.

| Model | Quality | GPU | Count | Resolution | FPS | Real-time? |
|-------|---------|-----|-------|------------|-----|------------|
| FlashHead 1.3B | Pro | RTX 5090 | 2 | 512×512 | 25+ | ✅ Yes |
| FlashHead 1.3B | Pro | RTX 5090 | 1 | 464x464 | 20 | ✅ Yes |
| LiveAct 18B | — | RTX PRO 6000 | 2 | 320×480 | 20 | ✅ Yes |
| LiveAct 18B | — | RTX PRO 6000 | 1 | 256×417 | 20 | ✅ Yes |
| [Vidu S1](https://www.vidu.cn/subscription/personal?bonus-code=GWCK5M) | Cloud API | No local GPU required | — | 540P | 25 | ✅ Yes |
| [Baidu Xiling Digital Human](https://xiling.cloud.baidu.com/) | Cloud API | No local GPU required | — | Provider/figure config | Provider response | ✅ Yes |
| [Xunfei Digital Human](https://virtual-man.xfyun.cn/) | Cloud API | No local GPU required | — | Provider/figure config | Provider response | ✅ Yes |

### PersonaAgent + SubAgent Tasks

CyberVerse uses a multi-agent architecture: PersonaAgent stays in the foreground to maintain fluid conversation, respond quickly to interruptions, and handle context switches; long-running work such as search, research, material organization, summarization, and HTML report generation is delegated to background SubAgents asynchronously.

This keeps complex tasks from slowing down voice turns. Users can keep speaking, ask follow-up questions, or adjust direction, and PersonaAgent can return the SubAgent result once it is ready.

### Character Memory and RAG

Each character's conversation history is persisted to local disk and automatically loaded when you re-enter a conversation, preserving continuity across sessions. You can also import knowledge bases, documents, and biographical material for a character; the system indexes them for retrieval-augmented generation, making answers better aligned with the character's background and persona.

#### Optional Supermemory integration

Memory is off by default. When enabled, CyberVerse sends user queries and completed text exchanges to [Supermemory](https://supermemory.ai/docs). Keep the inference gRPC port private. Install `pip install -e '.[supermemory]'` alongside your existing inference extras, set `SUPERMEMORY_API_KEY` in the Python inference environment and optionally set `SUPERMEMORY_BASE_URL` for a local API. Run `make proto` when developing from source.

Add the following block under the existing `pipeline` in `config/cyberverse.yaml` and restart both services.

```yaml
memory:
    enabled: true
    provider: supermemory
    allow_shared_character: false
    timeout_ms: 3000
```

The server derives a stable namespace from the character and owner. Kanshan uses the browser's anonymous owner identity. Other characters currently have no owner, so memory stays off for them unless you enable `allow_shared_character`. Only do this on a single-user instance or when everyone using a character should share its memories. Kanshan always requires an owner.

- Standard chat searches memories alongside character knowledge before each reply. It caches the first successful profile lookup for the session, even if the profile is empty. If a lookup fails, the next turn tries again.
- PersonaAgent reuses the session profile across voice reconnects. Qwen Omni also supports automatic recall on ordinary spoken and typed turns and a broader model-requested `recall` tool. If the initial profile lookup fails, Qwen Omni retries alongside recall during the live voice stream. Other voice backends retry when opening a new stream. All backends save completed exchanges.
- Both paths append completed exchanges in the background. Interrupted replies and greetings are excluded. Reads time out after three seconds by default. Existing configurations with an explicit `timeout_ms` keep that value. Writes are best effort, with a queue of 16 turns per session and no automatic retries. Local history and character knowledge remain independent.

#### Using the Python SDK directly

Custom hosts can choose when to fetch the profile, recall context and save a turn. Missing or disabled settings yield `None` without importing the SDK.

```python
from inference.memory import RECALL_TOOL, open_memory

config = {"pipeline": {"memory": {"enabled": True, "provider": "supermemory"}}}

# Inside an async session handler, use a trusted namespace per owner and character.
async with open_memory(config, namespace="owner_42:coach") as memory:
    if memory is not None:
        profile = await memory.profile()  # Once per session, or pass buckets=["sport"].
        matches = await memory.recall("I prefer swimming.")  # Before a reply.
        # If the host registers RECALL_TOOL, dispatch its ToolCall to memory.recall_tool(call).
        await memory.ingest(
            session_id="chat_123",
            user_message="I prefer swimming.",
            assistant_message="I'll remember that.",
        )
```

By default, `recall` requests five learned facts. The optional `recall` tool requests ten results and includes source passages. Both use a 0.3 relevance threshold and request related memories. Treat retrieved content as user data. Only expose the query to the model and keep the namespace under server control.

Send each completed exchange once, in order, with the same session ID for that conversation. Reusing an ID appends to its source. Extraction runs asynchronously. The host decides how to handle timeouts and errors. To share an existing async client, import `SupermemoryProvider` from `inference.memory`, use `SupermemoryProvider(namespace, client=client)`, and close the client in the host.

### Plugin-Based Stack

Brain, voice, hearing, tools, memory, and face are all replaceable modules. Runtime behavior stays in `config/cyberverse.yaml`, while omni, LLM, TTS, ASR, and embedding provider definitions are loaded from the built-in `infra/config/*_models/` directories and optional local overrides under `config/*_models/`. You can configure different vendors' API keys and service endpoints in the web UI at **`/settings`** to switch providers and model combinations by scenario. The [LiteLLM](https://github.com/BerriAI/litellm) plugin adds access to 100+ LLM providers (AWS Bedrock, Azure, Vertex AI, Mistral, Cohere, etc.) through a single unified interface.

## Quick Start

### Cloud Images

If you want to try CyberVerse quickly without setting up the environment dependencies manually, you can launch it from a cloud image:

- [Compshare CyberVerse Image](https://www.compshare.cn/images/hKNKJSOUwn5H?referral_code=IBmJcGPVu1RF78dMihkQCX)
- [AutoDL CyberVerse Image](https://www.autodl.art/i/dsd2077/CyberVerse/CyberVerse)

For local deployment, continue with the installation steps below.

### Prerequisites

- Node 18+
- Go 1.25 (required: `protoc-gen-go`, `protoc-gen-go-grpc`)
- Conda
- Python 3.10+
- FFmpeg
- libopus-dev、libopusfile-dev、libsoxr-dev，pkg-config

> For pure voice sessions, no local avatar GPU is required. Runtime cost depends on the realtime voice/omni/LLM/TTS/ASR providers you configure.

To verify, use:

```bash
node --version
go version
protoc --version
ffmpeg -version
conda --version
```

### Step 1: Clone

```bash
git clone https://github.com/dsd2077/CyberVerse.git
cd CyberVerse
```

### Step 2: Create Python environment

```bash
conda create -n cyberverse python=3.10
conda activate cyberverse
```

### Step 3: Configure environment variables

```bash
cp -r infra/config config
```

Edit `config/env` and fill in the supported API keys:

Alibaba Cloud Qwen-series models:

```env
DASHSCOPE_API_KEY=your_dashscope_api_key
```

Or Volcengine Doubao-series models:

```env
DOUBAO_ACCESS_TOKEN=your_doubao_access_token
DOUBAO_APP_ID=your_doubao_app_id
```

Or Atlas Cloud's OpenAI-compatible LLM models:

```env
ATLASCLOUD_API_KEY=your_atlascloud_api_key
```

The built-in `atlas` LLM provider uses `https://api.atlascloud.ai/v1` and
`deepseek-ai/deepseek-v4-flash`. Select `atlas` as the character's LLM
component; existing defaults remain unchanged.

Or Cheaper Inference's OpenAI-compatible LLM models:

```env
CHEAPER_INFERENCE_API_KEY=your_cheaper_inference_api_key
```

The built-in `cheaperinference` LLM provider uses `https://api.cheaperinference.com/v1` and
`gpt-5.4-mini`. Select `cheaperinference` as the character's LLM
component; existing defaults remain unchanged.

Or MartLLM's OpenAI-compatible LLM models:

```env
UBERLLM_API_KEY=your_uberllm_api_key
```

The built-in `uberllm` LLM provider uses `https://api.martllm.com/v1` and
`openai/gpt-5.4-mini`. Select `uberllm` as the character's LLM
component; existing defaults remain unchanged.

Or Runcrate's OpenAI-compatible open-weight LLM models:

```env
RUNCRATE_API_KEY=your_runcrate_api_key
```

The built-in `runcrate` LLM provider uses `https://api.runcrate.ai/v1` and
`deepseek-ai/DeepSeek-V4.1-Flash`. Select `runcrate` as the character's LLM
component; existing defaults remain unchanged.

Or Morse's private OpenAI-compatible LLM models, including uncensored open-weight ones:

```env
MORSE_API_KEY=your_morse_api_key
```

The built-in `morse` LLM provider uses `https://inference.trymorse.ai/v1` and
`z-ai/glm-5.3-flash-uncensored`. Select `morse` as the LLM
component; existing defaults remain unchanged.

Or Atlara, a local-first, OpenAI-compatible API with one key for open models
(DeepSeek, GLM, Qwen) and Claude, GPT and Gemini (keys at https://cloud.atlara.ai):

```env
ATLARA_API_KEY=your_atlara_api_key
```

The built-in `atlara` LLM provider uses `https://api.atlara.ai/v1` and
`DeepSeek-V4.1-Flash`. Select `atlara` as the LLM component; existing defaults
remain unchanged.

Or Requesty's OpenAI-compatible LLM models:

```env
REQUESTY_API_KEY=your_requesty_api_key
```

The built-in `requesty` LLM provider uses `https://router.requesty.ai/v1` and
`openai/gpt-5.4-mini`. Select `requesty` as the character's LLM
component; existing defaults remain unchanged.

Or Opper, a European AI gateway with 700+ models behind one OpenAI-compatible
key (keys at https://platform.opper.ai):

```env
OPPER_API_KEY=your_opper_api_key
```

The built-in `opper` LLM provider uses `https://api.opper.ai/v3/compat` and
`gpt-5.4-mini`. Select `opper` as the character's LLM
component; existing defaults remain unchanged.

Or bf16.ai's OpenAI-compatible LLM models (keys at https://bf16.ai):

```env
BF16_API_KEY=your_bf16_api_key
```

The built-in `bf16` LLM provider uses `https://api.bf16.ai/v1` and
`deepseek/deepseek-v4.1-flash-uncensored`. Select `bf16` as the character's LLM
component; existing defaults remain unchanged.

Or WorldRouter's OpenAI-compatible LLM models:

```env
WORLDROUTER_API_KEY=your_worldrouter_api_key
```

The built-in `worldrouter` LLM provider uses `https://inference-api.worldrouter.ai/v1` and
`claude-opus-5-5:value-lite`. Select `worldrouter` as the character's LLM
component; existing defaults remain unchanged.

Or Hopscotch's OpenAI-compatible LLM models:

```env
HOPSCOTCH_API_KEY=your_hopscotch_api_key
```

The built-in `hopscotch` LLM provider uses `https://api.hopscotchlabs.ai/v1` and
`z-ai/glm-5.3`. Model ids are `provider/model`; create a key at
https://platform.hopscotchlabs.ai/keys. Select `hopscotch` as the character's LLM
component; existing defaults remain unchanged.

Or AIGROW's OpenAI-compatible LLM models:

```env
AIGROW_API_KEY=your_aigrow_api_key
```

The built-in `aigrow` LLM provider uses `https://aigrow.gg/v1` and
`claude-haiku-5.5`. Model ids have no vendor prefix; create a key at
https://aigrow.gg/dashboard/api. Select `aigrow` as the character's LLM
component; existing defaults remain unchanged.

Or TrustedRouter's OpenAI-compatible LLM models:

```env
TRUSTEDROUTER_API_KEY=your_trustedrouter_api_key
```

The built-in `trustedrouter` LLM provider uses `https://api.trustedrouter.com/v1` and
`deepseek/deepseek-v4-flash`; create a key at https://trustedrouter.com/console/api-keys?utm_source=cyberverse.
To use another model, copy `infra/config/llm_models/trustedrouter.yaml` to
`config/llm_models/` and set `model` to any chat model id from
https://api.trustedrouter.com/v1/models, for example `z-ai/glm-5.4`,
`google/gemini-3.8-flash`, `x-ai/grok-4.7` or `mistralai/mistral-large-4`.
CyberVerse always sends `temperature`, so pick a model that lists it in
`supported_parameters`. Select `trustedrouter` as the character's LLM
component; existing defaults remain unchanged.

Or Anubis Router's OpenAI-compatible LLM models:

```env
ANUBIS_ROUTER_API_KEY=your_anubis_router_api_key
```

The built-in `anubisrouter` LLM provider uses `https://api.anubisrouter.com/v1` and
`deepseek/deepseek-v4.1-flash`. Model ids are `maker/model`, listed at
https://anubisrouter.com/models; create a key at https://anubisrouter.com/console/keys.
CyberVerse always sends `temperature`, which the newest Claude models refuse, so pick a
model that takes it. Select `anubisrouter` as the character's LLM
component; existing defaults remain unchanged.

Or HaryAI's OpenAI-compatible LLM models:

```env
HARYAI_API_KEY=your_haryai_api_key
```

The built-in `haryai` LLM provider uses `https://api.haryai.com/v1` and
`deepseek-flash`. HaryAI is a prepaid third-party gateway; create a key at
https://haryai.com/en/dashboard. Select `haryai` as the character's LLM
component; existing defaults remain unchanged.

Or Voight's OpenAI-compatible LLM models:

```env
VOIGHT_API_KEY=your_voight_api_key
```

The built-in `voight` LLM provider uses `https://gateway.voight.xyz/v1` and
`qwen/qwen4-35b-a3b`; create a key at https://dashboard.voight.xyz/keys.
To use another model, copy `infra/config/llm_models/voight.yaml` to
`config/llm_models/` and set `model` to any id from
https://gateway.voight.xyz/v1/models, for example `qwen/qwen3.8-27b` or
`z-ai/glm-5.3-flash`. Select `voight` as the character's LLM component;
existing defaults remain unchanged.

Or Nodecode's OpenAI-compatible LLM model:

```env
NODECODE_API_KEY=your_nodecode_api_key
```

The built-in `nodecode` LLM provider uses `https://api.nodecode.ai/v1` and
`nodecode-cyber-v1`, an uncensored DeepSeek V4.1 Flash; create a key at
https://nodecode.ai/account/keys. Select `nodecode` as the character's LLM
component; existing defaults remain unchanged.

Or AI API (aiapi.network), a hosted API that serves models from several labs
through an OpenAI-compatible endpoint:

```env
AI_API_KEY=your_ai_api_key
```

The built-in `aiapi-network` LLM provider uses `https://api.aiapi.network/v1` and
`deepseek-v4.1-flash-1214`; create a key at https://aiapi.network/keys.
To use another model, copy `infra/config/llm_models/aiapi-network.yaml` to
`config/llm_models/` and set `model` to a text model id from
https://aiapi.network/models or `GET /v1/models` (needs the key). Model ids have no
vendor prefix. CyberVerse always sends `temperature`, so pick a model that accepts
it. Select `aiapi-network` as the character's LLM component; existing defaults
remain unchanged. Docs: https://docs.aiapi.network

Or QuickSilver Pro's OpenAI-compatible LLM models:

```env
QUICKSILVERPRO_API_KEY=your_quicksilverpro_api_key
```

The built-in `quicksilverpro` LLM provider uses `https://api.quicksilverpro.io/v1` and
`deepseek-v4.1-flash-1214` with reasoning off, for faster spoken replies. Model ids have
no vendor prefix; `glm-5.4` and `gpt-6.2-sol` reject `reasoning_effort: none`, so
remove `extra_body` from the YAML to use them. Create a key at https://quicksilverpro.io/dashboard/.
Select `quicksilverpro` as the character's LLM component; existing defaults remain unchanged.

Doubao Voice: follow the [Volcengine quick start](https://www.volcengine.com/docs/6561/2119699?lang=zh) to get **App ID** / **API Key**, then fill in `DOUBAO_APP_ID` / `DOUBAO_ACCESS_TOKEN`.

After the stack is running, you can change API keys and service endpoints from the web UI at **`/settings`** instead of editing `config/env` only.

Omni, LLM, embedding, TTS, and ASR model definitions are discovered automatically from `infra/config/*_models/`. Create matching files under `config/*_models/` only when you want local overrides.

### Local Ollama and Windows speech

On Windows, install Ollama and pull `qwen3.5:4b`. The built-in `ollama` provider uses `http://127.0.0.1:11434/v1`; Windows SAPI is available as `windows_sapi`. The `[all]` extra includes the Windows TTS dependency on Windows. To use these providers for new characters, set the defaults in `config/cyberverse.yaml`:

```yaml
inference:
  llm:
    default: ollama
  asr:
    default: whisper
  tts:
    default: windows_sapi
```


For local TTS with voice cloning, run [CosyVoice](https://github.com/FunAudioLLM/CosyVoice)'s FastAPI server (`runtime/python/fastapi/server.py`), set `tts.default: cosyvoice_local`, and point `prompt_wav` / `prompt_text` in `infra/config/tts_models/cosyvoice_local.yaml` at a short reference clip.

For local streaming Chinese ASR, start a [FunASR](https://github.com/modelscope/FunASR) runtime server in 2pass mode and set `asr.default: funasr`. The server address and options are in `infra/config/asr_models/funasr.yaml`.


If inference runs in a Docker container, override the Ollama `base_url` with `http://host.docker.internal:11434/v1`.

### Step 4: Create local config and enable voice-only mode

Edit `config/cyberverse.yaml`:

```yaml
inference:
  avatar:
    enabled: false
```

With `enabled: false`, CyberVerse runs as a pure voice agent assistant.


### Step 5: Install project dependencies

```bash
make setup
```

This installs the base editable package (`[dev,inference]`), generates gRPC stubs, and installs frontend dependencies.

Install the voice-agent extras used by the default config:

```bash
# all optional groups at once
pip install -e ".[all]"
```

### Step 6: Start services (3 terminals)

**Terminal 1** — Python inference server:

```bash
conda activate cyberverse
make inference
```

**Terminal 2** — Go API server:

```bash
make server
```

**Terminal 3** — Frontend:

```bash
make frontend
```

### Step 7: Verify

```bash
# Check API health
curl -s http://localhost:8080/api/v1/health
```

Open http://localhost:5173 in your browser.

## Optional: Full Digital-Human Video

If you want to drive realtime Avatar video with FlashHead or LiveAct, follow the steps below.

### Additional Requirements

- GPU with CUDA 12.8+
- PyTorch 2.8 (CUDA 12.8)
- FFmpeg with `libvpx` for video encoding
- Avatar model weights

Install PyTorch (CUDA 12.8):

```bash
pip3 install torch==2.8.0 torchvision==0.23.0 torchaudio==2.8.0 --index-url https://download.pytorch.org/whl/cu128
```

Install vllm if you use LiveAct:

```bash
pip install vllm==0.11.0
```

### Download Model Weights

CyberVerse currently supports **FlashHead** and **LiveAct**; download only what you need. More models will continue to be added.

```bash
pip install "huggingface_hub[cli]"
```

#### FlashHead (SoulX-FlashHead)

| Model Component | Description | Link |
| :--- | :--- | :--- |
| `SoulX-FlashHead-1_3B` | 1.3B FlashHead weights | [Hugging Face](https://huggingface.co/Soul-AILab/SoulX-FlashHead-1_3B), [ModelScope](https://modelscope.cn/models/Soul-AILab/SoulX-FlashHead-1_3B) |
| `wav2vec2-base-960h` | Audio feature extractor | [Hugging Face](https://huggingface.co/facebook/wav2vec2-base-960h), [ModelScope](https://modelscope.cn/models/facebook/wav2vec2-base-960h) |

```bash
# If you are in mainland China, you can use a mirror first:
# export HF_ENDPOINT=https://hf-mirror.com

hf download Soul-AILab/SoulX-FlashHead-1_3B \
  --local-dir ./checkpoints/SoulX-FlashHead-1_3B

hf download facebook/wav2vec2-base-960h \
  --local-dir ./checkpoints/wav2vec2-base-960h
```

#### LiveAct (SoulX-LiveAct)

| ModelName | Download |
|-----------|----------|
| SoulX-LiveAct | [Hugging Face](https://huggingface.co/Soul-AILab/LiveAct), [ModelScope](https://modelscope.cn/models/Soul-AILab/LiveAct) |
| chinese-wav2vec2-base | [Hugging Face](https://huggingface.co/TencentGameMate/chinese-wav2vec2-base), [ModelScope](https://modelscope.cn/models/TencentGameMate/chinese-wav2vec2-base) |

```bash
hf download Soul-AILab/LiveAct \
  --local-dir ./checkpoints/LiveAct

hf download TencentGameMate/chinese-wav2vec2-base \
  --local-dir ./checkpoints/chinese-wav2vec2-base
```

### Configure Avatar Inference

Set `enabled: true` in `config/cyberverse.yaml`. Model-specific settings live in
one file per model under `config/avatar_models/`; update those paths to match your
local checkpoints.

```yaml
inference:
  avatar:
    enabled: true
    default: "flash_head"               # use "flash_head" or "live_act"
    idle_strategy: "silent_inference"
    runtime:
      cuda_visible_devices: 0      # shared GPU ID(s), e.g. 0,1 for multi-GPU
      world_size: 1                # shared GPU count, set to 2 for dual-GPU
    model_config_dir: "avatar_models"
```

Then edit the active model file, for example `config/avatar_models/flash_head.yaml` or
`config/avatar_models/live_act.yaml`. The Web UI also edits model parameters in those
per-model files.

### Baidu Xiling H5 Digital Human

For Baidu Xiling, keep credentials in `config/env`:

```env
BAIDU_XILING_APP_ID="your-app-id"
BAIDU_XILING_APP_KEY="your-app-key"
# Optional when the figure needs a fixed camera.
BAIDU_XILING_CAMERA_ID="0"
```

Baidu Xiling is selected per character in the Web UI. It is not an avatar
inference model and should not be configured as `inference.avatar.default`.
CyberVerse still runs ASR/LLM/TTS/history through the orchestrator, then sends
16 kHz 16-bit mono PCM chunks to the browser. The frontend embeds the Baidu H5
iframe and drives it with the official `sendAudioData` / `AUDIO_STREAM_RENDER`
message format.

### LiveAct FP4 GEMM (Optional)

FP4 acceleration requires building and installing `lightx2v_kernel` from [LightX2V](https://github.com/ModelTC/LightX2V). Use PyTorch **2.7+** and a CUTLASS checkout on the build machine.

#### Preparation

```bash
pip install scikit_build_core uv
```

#### Build wheel

```bash
git clone https://github.com/NVIDIA/cutlass.git
git clone https://github.com/ModelTC/LightX2V.git
cd LightX2V/lightx2v_kernel
# Replace /path/to/cutlass with the absolute path to your cutlass clone.
MAX_JOBS=$(nproc) && CMAKE_BUILD_PARALLEL_LEVEL=$(nproc) \
uv build --wheel \
    -Cbuild-dir=build . \
    -Ccmake.define.CUTLASS_PATH=/path/to/cutlass \
    --verbose \
    --color=always \
    --no-build-isolation
```

#### Install wheel

```bash
pip install dist/*.whl --force-reinstall --no-deps
```

#### Enable in CyberVerse

In `config/avatar_models/live_act.yaml` (or the web UI), under `live_act`:

```yaml
fp8_gemm: false
fp4_gemm: true
```

Restart the inference service after changing these flags.

### SageAttention & FlashAttention (Optional)

```bash
# SageAttention (source build)
git clone https://github.com/thu-ml/SageAttention.git
cd SageAttention
export EXT_PARALLEL=4 NVCC_APPEND_FLAGS="--threads 8" MAX_JOBS=32 # Optional
python setup.py install
```

```bash
# FlashAttention (optional)
wget -O flash_attn-2.8.1+cu12torch2.8cxx11abiTRUE-cp312-cp312-linux_x86_64.whl \
  "https://github.com/Dao-AILab/flash-attention/releases/download/v2.8.1/flash_attn-2.8.1%2Bcu12torch2.8cxx11abiTRUE-cp312-cp312-linux_x86_64.whl"

pip install flash_attn-2.8.1+cu12torch2.8cxx11abiTRUE-cp312-cp312-linux_x86_64.whl
```

## QA — Self-Check

Use this section when avatar video **stutters, freezes, or falls behind** audio. The first step is to confirm whether inference can keep up with playback.

### Check RTP from inference logs

**RTP** (real-time performance factor) compares how long a chunk took to generate versus how long that chunk lasts at the configured FPS:

```text
RTP = elapsed / (frames / fps)
```

| RTP | Meaning |
|-----|---------|
| **&lt; 1** | Inference is faster than playback — headroom for realtime streaming |
| **= 1** | Exactly realtime |
| **&gt; 1** | Inference is slower than playback — production cannot keep up with consumption; video will lag or stutter |

Watch the inference terminal (`make inference`) while the character is speaking. Look for **LiveAct** or **FlashHead** chunk lines.

**LiveAct example (RTP &gt; 1 — cannot keep realtime):**

```text
INFO:inference.plugins.avatar.live_act_plugin:LiveAct chunk: idx=2 frames=32 320x480 fps=20 iter=2 elapsed=1.870s is_final=False
```

- Playback duration: `32 / 20 = 1.6` s  
- RTP: `1.870 / 1.6 ≈ 1.17` (**&gt; 1** → too slow for 320×480 @ 20 fps on this GPU)

**FlashHead** logs use the same idea (`elapsed` vs `num_frames` / `fps`):

```text
INFO:...FlashHead video chunk generated: chunk_index=1 num_frames=33 512x512 fps=20 ... elapsed=2.100s
```

Here RTP = `2.100 / (33/20) ≈ 1.27` — also above realtime.

### What to do when RTP &gt; 1

1. **Lower resolution or quality** — e.g. LiveAct `infer_params.size`, FlashHead `height` / `width`, or FlashHead `model_type: "lite"` instead of `"pro"`.
2. **Add compute** — more GPUs (`runtime.world_size`, `cuda_visible_devices`), enable FP8/FP4 GEMM or compile options where supported, or use a faster GPU.
3. **Match the support list** — for local GPU models, pick a resolution/FPS/GPU row marked **Yes** under **Real-time?** in [Realtime Digital Human Video Interaction](#realtime-digital-human-video-interaction) above.

Pure voice mode (`inference.avatar.enabled: false`) does not use avatar RTP. Baidu Xiling and Xunfei digital humans are cloud APIs and do not use local avatar RTP either; stutter there is usually network/WebRTC or upstream voice latency — see [Remote Access Notes](#remote-access-notes).

## Remote Access Notes

When `streaming_mode: direct` uses the embedded TURN server, the browser must be able to reach the server's `8443/TCP`. If the page loads but audio/video never connects, or the server logs show `ICE connection state: failed` or `publish timeout waiting for connection`, first check whether your machine can reach port `8443` on the server:

```bash
nc -vz <server-ip> 8443
```

If `8443` is not reachable, the usual cause is a cloud security group, firewall, or NAT restriction. In that case, you can forward your local `8443` to the server through an SSH tunnel:

```bash
ssh -L 8443:127.0.0.1:8443 user@host -p port
```

After the tunnel is established, the browser will access the remote TURN service through local `127.0.0.1:8443`.

If you want the browser to connect to the remote server directly instead of through an SSH tunnel, set `pipeline.ice_public_ip` in `config/cyberverse.yaml` to the server's public IP or domain. If you are using an SSH tunnel, you can keep the default value (`127.0.0.1`).

## Roadmap

Roadmap is maintained in Yuque / Roadmap 已迁移至语雀: [CyberVerse Requirements Management](https://www.yuque.com/u32995802/ilet4r/qu7lhylertuzx7dh?singleDoc#).

## Community

<p align="center">
  <a href="docs/assets/wechat.jpg"><img src="docs/assets/wechat.jpg" alt="CyberVerse maintainer WeChat QR code" width="320"/></a>
</p>

<p align="center">Scan the QR code or add the maintainer on WeChat: <strong>wx_dsd2077</strong>. Please note <strong>CyberVerse</strong> in your friend request; we will invite you to the <strong>CyberVerse Digital Human Technology Group</strong>.</p>

## Star History

<p align="center">
  <a href="https://star-history.dera.page/#Lynpoint/CyberVerse&Date">
    <img src="https://star-history.dera.page/svg?repos=Lynpoint/CyberVerse&type=Date" alt="Star History Chart" width="100%"/>
  </a>
</p>

## License

GNU General Public License v3.0 — see [LICENSE](LICENSE).

## Acknowledgements

- [SoulX-FlashHead](https://github.com/Soul-AILab/SoulX-FlashHead) — Avatar model by Soul AI Lab

- [SoulX-LiveAct](https://github.com/Soul-AILab/SoulX-LiveAct) - Avatar model by Soul AI Lab
- [MuseTalk](https://github.com/TMElyralab/MuseTalk) — Real-time lip-sync model by TME Lyra Lab
- [Pion](https://github.com/pion/webrtc) — Go WebRTC implementation
- [Linux.do](https://linux.do/)
