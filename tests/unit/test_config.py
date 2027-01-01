"""Tests for config loader with regex-based env var substitution."""
import os
import tempfile
from pathlib import Path

import pytest

from inference.core.config import load_config


def test_bf16_template_preserves_container_key(monkeypatch):
    monkeypatch.setenv("BF16_API_KEY", "container-key")
    config = load_config("infra/config/cyberverse.yaml")
    assert config["inference"]["llm"]["bf16"]["api_key"] == "container-key"


def test_worldrouter_template_preserves_container_key(monkeypatch):
    monkeypatch.setenv("WORLDROUTER_API_KEY", "sk-worldrouter-test")
    config = load_config("infra/config/cyberverse.yaml")
    assert config["inference"]["llm"]["worldrouter"]["api_key"] == "sk-worldrouter-test"


def test_hopscotch_template_preserves_container_key(monkeypatch):
    monkeypatch.setenv("HOPSCOTCH_API_KEY", "hs-hopscotch-test")
    monkeypatch.setenv("WORLDROUTER_API_KEY", "sk-worldrouter-test")
    config = load_config("infra/config/cyberverse.yaml")
    assert config["inference"]["llm"]["hopscotch"]["api_key"] == "hs-hopscotch-test"
    assert config["inference"]["llm"]["worldrouter"]["api_key"] == "sk-worldrouter-test"


def test_aigrow_template_preserves_container_key(monkeypatch):
    monkeypatch.setenv("AIGROW_API_KEY", "gw-aigrow-test")
    monkeypatch.setenv("WORLDROUTER_API_KEY", "sk-worldrouter-test")
    config = load_config("infra/config/cyberverse.yaml")
    assert config["inference"]["llm"]["aigrow"]["api_key"] == "gw-aigrow-test"
    assert config["inference"]["llm"]["worldrouter"]["api_key"] == "sk-worldrouter-test"


def test_trustedrouter_template_preserves_container_key(monkeypatch):
    monkeypatch.setenv("TRUSTEDROUTER_API_KEY", "sk-tr-trustedrouter-test")
    monkeypatch.setenv("HOPSCOTCH_API_KEY", "hs-hopscotch-test")
    config = load_config("infra/config/cyberverse.yaml")
    assert config["inference"]["llm"]["trustedrouter"]["api_key"] == "sk-tr-trustedrouter-test"
    assert config["inference"]["llm"]["hopscotch"]["api_key"] == "hs-hopscotch-test"


def test_anubisrouter_template_preserves_container_key(monkeypatch):
    monkeypatch.setenv("ANUBIS_ROUTER_API_KEY", "anubis-router-test")
    monkeypatch.setenv("HOPSCOTCH_API_KEY", "hs-hopscotch-test")
    config = load_config("infra/config/cyberverse.yaml")
    assert config["inference"]["llm"]["anubisrouter"]["api_key"] == "anubis-router-test"
    assert config["inference"]["llm"]["hopscotch"]["api_key"] == "hs-hopscotch-test"


def test_haryai_template_preserves_container_key(monkeypatch):
    monkeypatch.setenv("HARYAI_API_KEY", "sk-haryai-test")
    monkeypatch.setenv("HOPSCOTCH_API_KEY", "hs-hopscotch-test")
    config = load_config("infra/config/cyberverse.yaml")
    assert config["inference"]["llm"]["haryai"]["api_key"] == "sk-haryai-test"
    assert config["inference"]["llm"]["hopscotch"]["api_key"] == "hs-hopscotch-test"


def test_voight_template_preserves_container_key(monkeypatch):
    monkeypatch.setenv("VOIGHT_API_KEY", "vk-voight-test")
    config = load_config("infra/config/cyberverse.yaml")
    assert config["inference"]["llm"]["voight"]["api_key"] == "vk-voight-test"


def test_nodecode_template_preserves_container_key(monkeypatch):
    monkeypatch.setenv("NODECODE_API_KEY", "sk-nc-nodecode-test")
    config = load_config("infra/config/cyberverse.yaml")
    assert config["inference"]["llm"]["nodecode"]["api_key"] == "sk-nc-nodecode-test"


def test_aiapi_network_template_preserves_container_key(monkeypatch):
    monkeypatch.setenv("AI_API_KEY", "aiapi-network-test")
    monkeypatch.setenv("HOPSCOTCH_API_KEY", "hs-hopscotch-test")
    config = load_config("infra/config/cyberverse.yaml")
    assert config["inference"]["llm"]["aiapi-network"]["api_key"] == "aiapi-network-test"
    assert config["inference"]["llm"]["hopscotch"]["api_key"] == "hs-hopscotch-test"


def test_quicksilverpro_template_preserves_container_key(monkeypatch):
    monkeypatch.setenv("QUICKSILVERPRO_API_KEY", "sk-quicksilverpro-test")
    monkeypatch.setenv("TRUSTEDROUTER_API_KEY", "sk-tr-trustedrouter-test")
    config = load_config("infra/config/cyberverse.yaml")
    assert config["inference"]["llm"]["quicksilverpro"]["api_key"] == "sk-quicksilverpro-test"
    assert config["inference"]["llm"]["trustedrouter"]["api_key"] == "sk-tr-trustedrouter-test"


def test_load_config_basic():
    config = load_config("infra/config/cyberverse.yaml")
    assert config["server"]["http_port"] == 8080
    assert config["inference"]["avatar"]["enabled"] is True
    assert config["inference"]["avatar"]["default"] in {"flash_head", "live_act", "baidu_xiling"}
    assert set(config["inference"]["avatar"]["runtime"].keys()) == {
        "cuda_visible_devices",
        "world_size",
    }
    assert set(config["warmup"].keys()) == {"enabled", "distributed"}
    flash_head = config["inference"]["avatar"]["flash_head"]
    assert flash_head["compile_model"] is True
    assert flash_head["compile_vae"] is True
    assert flash_head["dist_worker_main_thread"] is True
    infer_params = config["inference"]["avatar"]["flash_head"]["infer_params"]
    assert set(infer_params.keys()) == {
        "frame_num",
        "motion_frames_latent_num",
        "tgt_fps",
        "sample_rate",
        "sample_shift",
        "color_correction_strength",
        "cached_audio_duration",
        "num_heads",
        "height",
        "width",
    }
    live_act_infer_params = config["inference"]["avatar"]["live_act"]["infer_params"]
    live_act = config["inference"]["avatar"]["live_act"]
    assert live_act["dist_worker_main_thread"] is True
    assert live_act["fp8_gemm"] is True
    assert live_act["fp4_gemm"] is False
    assert set(live_act_infer_params.keys()) == {
        "size",
        "fps",
        "audio_cfg",
    }
    assert "ws_url" not in config["inference"]["omni"]["doubao"]
    assert "base_url" not in config["inference"]["llm"]["qwen"]
    assert "system_prompt" not in config["inference"]["llm"]["qwen"]
    assert "system_prompt" not in config["inference"]["llm"]["openai"]
    atlas = config["inference"]["llm"]["atlas"]
    assert atlas["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert atlas["base_url"] == "https://api.atlascloud.ai/v1"
    assert atlas["model"] == "deepseek-ai/deepseek-v4-flash"
    cheaperinference = config["inference"]["llm"]["cheaperinference"]
    assert cheaperinference["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert cheaperinference["base_url"] == "https://api.cheaperinference.com/v1"
    assert cheaperinference["model"] == "gpt-5.4-mini"
    uberllm = config["inference"]["llm"]["uberllm"]
    assert uberllm["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert uberllm["base_url"] == "https://api.martllm.com/v1"
    assert uberllm["model"] == "openai/gpt-5.4-mini"
    runcrate = config["inference"]["llm"]["runcrate"]
    assert runcrate["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert runcrate["base_url"] == "https://api.runcrate.ai/v1"
    assert runcrate["model"] == "deepseek-ai/DeepSeek-V4.1-Flash"
    morse = config["inference"]["llm"]["morse"]
    assert morse["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert morse["base_url"] == "https://inference.trymorse.ai/v1"
    assert morse["model"] == "z-ai/glm-5.3-flash-uncensored"
    atlara = config["inference"]["llm"]["atlara"]
    assert atlara["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert atlara["base_url"] == "https://api.atlara.ai/v1"
    assert atlara["model"] == "DeepSeek-V4.1-Flash"
    requesty = config["inference"]["llm"]["requesty"]
    assert requesty["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert requesty["base_url"] == "https://router.requesty.ai/v1"
    assert requesty["model"] == "openai/gpt-5.4-mini"
    opper = config["inference"]["llm"]["opper"]
    assert opper["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert opper["base_url"] == "https://api.opper.ai/v3/compat"
    assert opper["model"] == "gpt-5.4-mini"
    bf16 = config["inference"]["llm"]["bf16"]
    assert bf16["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert bf16["base_url"] == "https://api.bf16.ai/v1"
    assert bf16["model"] == "deepseek/deepseek-v4.1-flash-uncensored"
    worldrouter = config["inference"]["llm"]["worldrouter"]
    assert worldrouter["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert worldrouter["base_url"] == "https://inference-api.worldrouter.ai/v1"
    assert worldrouter["model"] == "claude-opus-5-5:value-lite"
    hopscotch = config["inference"]["llm"]["hopscotch"]
    assert hopscotch["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert hopscotch["base_url"] == "https://api.hopscotchlabs.ai/v1"
    assert hopscotch["model"] == "z-ai/glm-5.3"
    aigrow = config["inference"]["llm"]["aigrow"]
    assert aigrow["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert aigrow["base_url"] == "https://aigrow.gg/v1"
    assert aigrow["model"] == "claude-haiku-5.5"
    trustedrouter = config["inference"]["llm"]["trustedrouter"]
    assert trustedrouter["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert trustedrouter["base_url"] == "https://api.trustedrouter.com/v1"
    assert trustedrouter["model"] == "deepseek/deepseek-v4-flash"
    assert trustedrouter["default_headers"] == {"X-Title": "CyberVerse"}
    anubisrouter = config["inference"]["llm"]["anubisrouter"]
    assert anubisrouter["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert anubisrouter["base_url"] == "https://api.anubisrouter.com/v1"
    assert anubisrouter["model"] == "deepseek/deepseek-v4.1-flash"
    haryai = config["inference"]["llm"]["haryai"]
    assert haryai["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert haryai["base_url"] == "https://api.haryai.com/v1"
    assert haryai["model"] == "deepseek-flash"
    voight = config["inference"]["llm"]["voight"]
    assert voight["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert voight["base_url"] == "https://gateway.voight.xyz/v1"
    assert voight["model"] == "qwen/qwen4-35b-a3b"
    nodecode = config["inference"]["llm"]["nodecode"]
    assert nodecode["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert nodecode["base_url"] == "https://api.nodecode.ai/v1"
    assert nodecode["model"] == "nodecode-cyber-v1"
    aiapi_network = config["inference"]["llm"]["aiapi-network"]
    assert aiapi_network["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert aiapi_network["base_url"] == "https://api.aiapi.network/v1"
    assert aiapi_network["model"] == "deepseek-v4.1-flash-1214"
    assert aiapi_network["default_headers"] == {"X-Title": "CyberVerse"}
    quicksilverpro = config["inference"]["llm"]["quicksilverpro"]
    assert quicksilverpro["plugin_class"] == "inference.plugins.llm.openai_plugin.OpenAILLMPlugin"
    assert quicksilverpro["base_url"] == "https://api.quicksilverpro.io/v1"
    assert quicksilverpro["model"] == "deepseek-v4.1-flash-1214"
    assert quicksilverpro["extra_body"] == {"reasoning_effort": "none"}
    assert "ws_url" not in config["inference"]["tts"]["qwen"]
    assert "ws_url" not in config["inference"]["asr"]["qwen"]


def test_env_var_substitution():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        f.write("key: ${TEST_CYBERVERSE_VAR}\n")
        f.flush()
        os.environ["TEST_CYBERVERSE_VAR"] = "hello_world"
        try:
            config = load_config(f.name)
            assert config["key"] == "hello_world"
        finally:
            del os.environ["TEST_CYBERVERSE_VAR"]
            os.unlink(f.name)


def test_load_config_loads_dotenv_next_to_config(monkeypatch, tmp_path):
    monkeypatch.delenv("TEST_CYBERVERSE_DOTENV_VAR", raising=False)
    monkeypatch.delenv("TEST_CYBERVERSE_DOTENV_QUOTED", raising=False)
    (tmp_path / ".env").write_text(
        """
# ignored
TEST_CYBERVERSE_DOTENV_VAR=from_dotenv
TEST_CYBERVERSE_DOTENV_QUOTED='quoted value'
ignored_line
""",
        encoding="utf-8",
    )
    config_path = tmp_path / "config.yaml"
    config_path.write_text(
        """
key: ${TEST_CYBERVERSE_DOTENV_VAR}
quoted: ${TEST_CYBERVERSE_DOTENV_QUOTED}
""",
        encoding="utf-8",
    )

    config = load_config(config_path)

    assert config["key"] == "from_dotenv"
    assert config["quoted"] == "quoted value"


def test_unmatched_env_var_preserved():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        f.write("key: ${NONEXISTENT_CYBERVERSE_VAR_12345}\n")
        f.flush()
        try:
            config = load_config(f.name)
            assert config["key"] == "${NONEXISTENT_CYBERVERSE_VAR_12345}"
        finally:
            os.unlink(f.name)


def test_path_not_substituted():
    """Ensure common env vars like PATH are NOT blindly substituted."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        f.write("my_path: /usr/local/bin\nother: literal_${not_a_var\n")
        f.flush()
        try:
            config = load_config(f.name)
            assert config["my_path"] == "/usr/local/bin"
        finally:
            os.unlink(f.name)


def test_missing_config_file():
    with pytest.raises(FileNotFoundError):
        load_config("/nonexistent/path.yaml")


def test_multiple_vars_in_one_line():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        f.write("url: ${TEST_HOST}:${TEST_PORT}\n")
        f.flush()
        os.environ["TEST_HOST"] = "localhost"
        os.environ["TEST_PORT"] = "8080"
        try:
            config = load_config(f.name)
            assert config["url"] == "localhost:8080"
        finally:
            del os.environ["TEST_HOST"]
            del os.environ["TEST_PORT"]
            os.unlink(f.name)


def test_conventional_model_dirs_are_loaded_from_infra_config_root():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        model_dir = root / "infra" / "config" / "llm_models"
        model_dir.mkdir(parents=True)
        (model_dir / "qwen.yaml").write_text(
            """
qwen:
  plugin_class: pkg.Qwen
  model: qwen-test
""",
            encoding="utf-8",
        )
        config_dir = root / "config"
        config_dir.mkdir()
        config_path = config_dir / "cyberverse.yaml"
        config_path.write_text("inference: {}\n", encoding="utf-8")

        config = load_config(config_path)

    assert config["inference"]["llm"]["qwen"]["plugin_class"] == "pkg.Qwen"
    assert config["inference"]["llm"]["qwen"]["model"] == "qwen-test"
    assert "default" not in config["inference"]["llm"]


def test_local_conventional_model_config_overrides_builtin_config():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        builtin_dir = root / "infra" / "config" / "tts_models"
        local_dir = root / "config" / "tts_models"
        builtin_dir.mkdir(parents=True)
        local_dir.mkdir(parents=True)
        (builtin_dir / "qwen.yaml").write_text(
            """
qwen:
  plugin_class: pkg.Builtin
  voice: BuiltinVoice
""",
            encoding="utf-8",
        )
        (local_dir / "qwen.yaml").write_text(
            """
qwen:
  plugin_class: pkg.Local
  voice: LocalVoice
""",
            encoding="utf-8",
        )
        config_path = root / "config" / "cyberverse.yaml"
        config_path.write_text("inference: {}\n", encoding="utf-8")

        config = load_config(config_path)

    assert config["inference"]["tts"]["qwen"]["plugin_class"] == "pkg.Local"
    assert config["inference"]["tts"]["qwen"]["voice"] == "LocalVoice"


def test_inline_conventional_model_config_wins_over_external_config():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        model_dir = root / "infra" / "config" / "asr_models"
        model_dir.mkdir(parents=True)
        (model_dir / "qwen.yaml").write_text(
            """
qwen:
  plugin_class: pkg.External
  model: external-asr
""",
            encoding="utf-8",
        )
        config_dir = root / "config"
        config_dir.mkdir()
        config_path = config_dir / "cyberverse.yaml"
        config_path.write_text(
            """
inference:
  asr:
    qwen:
      plugin_class: pkg.Inline
      model: inline-asr
""",
            encoding="utf-8",
        )

        config = load_config(config_path)

    assert config["inference"]["asr"]["qwen"]["plugin_class"] == "pkg.Inline"
    assert config["inference"]["asr"]["qwen"]["model"] == "inline-asr"


def test_conventional_model_config_expands_env_vars():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        model_dir = root / "infra" / "config" / "embedding_models"
        model_dir.mkdir(parents=True)
        (model_dir / "qwen.yaml").write_text(
            """
qwen:
  api_key: ${TEST_CYBERVERSE_EMBEDDING_KEY}
  model: text-embedding-test
""",
            encoding="utf-8",
        )
        config_dir = root / "config"
        config_dir.mkdir()
        config_path = config_dir / "cyberverse.yaml"
        config_path.write_text("inference: {}\n", encoding="utf-8")
        os.environ["TEST_CYBERVERSE_EMBEDDING_KEY"] = "embedding-key"
        try:
            config = load_config(config_path)
        finally:
            del os.environ["TEST_CYBERVERSE_EMBEDDING_KEY"]

    assert config["inference"]["embedding"]["qwen"]["api_key"] == "embedding-key"


def test_conventional_model_config_file_requires_one_top_level_model():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        model_dir = root / "infra" / "config" / "llm_models"
        model_dir.mkdir(parents=True)
        (model_dir / "bad.yaml").write_text(
            """
qwen: {}
openai: {}
""",
            encoding="utf-8",
        )
        config_dir = root / "config"
        config_dir.mkdir()
        config_path = config_dir / "cyberverse.yaml"
        config_path.write_text("inference: {}\n", encoding="utf-8")

        with pytest.raises(ValueError):
            load_config(config_path)


def test_avatar_model_config_dir_is_merged_relative_to_main_config():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        model_dir = root / "avatar_models"
        model_dir.mkdir()
        (model_dir / "flash_head.yaml").write_text(
            """
flash_head:
  plugin_class: pkg.FlashHead
  checkpoint_dir: /models/flash
  infer_params:
    width: 512
    height: 288
""",
            encoding="utf-8",
        )
        config_path = root / "cyberverse_config.yaml"
        config_path.write_text(
            """
inference:
  avatar:
    default: flash_head
    model_config_dir: avatar_models
""",
            encoding="utf-8",
        )

        config = load_config(config_path)

    assert config["inference"]["avatar"]["flash_head"]["plugin_class"] == "pkg.FlashHead"
    assert config["inference"]["avatar"]["flash_head"]["infer_params"]["height"] == 288


def test_inline_avatar_model_config_wins_over_external_config():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        model_dir = root / "avatar_models"
        model_dir.mkdir()
        (model_dir / "flash_head.yaml").write_text(
            """
flash_head:
  plugin_class: pkg.External
  compile_model: false
""",
            encoding="utf-8",
        )
        config_path = root / "cyberverse_config.yaml"
        config_path.write_text(
            """
inference:
  avatar:
    model_config_dir: avatar_models
    flash_head:
      plugin_class: pkg.Inline
      compile_model: true
""",
            encoding="utf-8",
        )

        config = load_config(config_path)

    assert config["inference"]["avatar"]["flash_head"]["plugin_class"] == "pkg.Inline"
    assert config["inference"]["avatar"]["flash_head"]["compile_model"] is True


def test_avatar_model_config_dir_expands_env_vars():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        model_dir = root / "avatar_models"
        model_dir.mkdir()
        (model_dir / "live_act.yaml").write_text(
            """
live_act:
  ckpt_dir: ${TEST_CYBERVERSE_MODEL_DIR}
""",
            encoding="utf-8",
        )
        config_path = root / "cyberverse_config.yaml"
        config_path.write_text(
            """
inference:
  avatar:
    model_config_dir: avatar_models
""",
            encoding="utf-8",
        )
        os.environ["TEST_CYBERVERSE_MODEL_DIR"] = "/models/live_act"
        try:
            config = load_config(config_path)
        finally:
            del os.environ["TEST_CYBERVERSE_MODEL_DIR"]

    assert config["inference"]["avatar"]["live_act"]["ckpt_dir"] == "/models/live_act"


def test_avatar_model_config_dir_missing_raises():
    with tempfile.TemporaryDirectory() as tmp:
        config_path = Path(tmp) / "cyberverse_config.yaml"
        config_path.write_text(
            """
inference:
  avatar:
    model_config_dir: avatar_models
""",
            encoding="utf-8",
        )

        with pytest.raises(FileNotFoundError):
            load_config(config_path)


def test_avatar_model_config_file_requires_one_top_level_model():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        model_dir = root / "avatar_models"
        model_dir.mkdir()
        (model_dir / "bad.yaml").write_text(
            """
flash_head: {}
live_act: {}
""",
            encoding="utf-8",
        )
        config_path = root / "cyberverse_config.yaml"
        config_path.write_text(
            """
inference:
  avatar:
    model_config_dir: avatar_models
""",
            encoding="utf-8",
        )

        with pytest.raises(ValueError):
            load_config(config_path)


@pytest.mark.parametrize(
    "env_value",
    [
        "a: b",  # a YAML mapping separator inside an env value
        "https://host:8080/v1#fragment",
        'he said "hi"',
        "line1\nline2",
    ],
)
def test_env_var_values_are_substituted_as_data_not_yaml_syntax(tmp_path, env_value):
    """Environment variables are substituted into the raw YAML text today, so a
    value containing YAML syntax (a colon, a comment marker, a quote, a newline)
    either corrupts the document or makes yaml.safe_load raise. Substitution
    must treat the value as data, not as a fragment of YAML source."""
    env_key = "TEST_CYBERVERSE_SPECIAL_VAR"
    os.environ[env_key] = env_value
    config_path = tmp_path / "config.yaml"
    config_path.write_text(f"key: ${{{env_key}}}\n", encoding="utf-8")
    try:
        assert load_config(config_path)["key"] == env_value
    finally:
        del os.environ[env_key]


@pytest.mark.parametrize(
    "env_value,expected",
    [("8080", 8080), ("1.5", 1.5), ("true", True), ("null", None)],
)
def test_single_placeholder_keeps_scalar_types(tmp_path, env_value, expected):
    """A bare ${VAR} value used to be parsed by YAML after text substitution,
    so numeric/boolean env values became typed scalars. Preserve that."""
    env_key = "TEST_CYBERVERSE_TYPED_VAR"
    os.environ[env_key] = env_value
    config_path = tmp_path / "config.yaml"
    config_path.write_text(f"key: ${{{env_key}}}\n", encoding="utf-8")
    try:
        assert load_config(config_path)["key"] == expected
        assert type(load_config(config_path)["key"]) is type(expected)
    finally:
        del os.environ[env_key]


def test_env_var_concatenation_and_unmatched_placeholders_still_work(tmp_path):
    """Values joined with surrounding text keep their literal characters, and
    placeholders with no matching env var are left untouched."""
    os.environ["TEST_CV_HOST"] = "localhost"
    os.environ["TEST_CV_PORT"] = "8080"
    config_path = tmp_path / "config.yaml"
    config_path.write_text(
        "url: ${TEST_CV_HOST}:${TEST_CV_PORT}\n"
        "missing: ${NONEXISTENT_CYBERVERSE_VAR_99999}\n",
        encoding="utf-8",
    )
    try:
        config = load_config(config_path)
        assert config["url"] == "localhost:8080"
        assert config["missing"] == "${NONEXISTENT_CYBERVERSE_VAR_99999}"
    finally:
        del os.environ["TEST_CV_HOST"]
        del os.environ["TEST_CV_PORT"]
