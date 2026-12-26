import asyncio
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from inference.server import InferenceServer


def _make_server(config: dict) -> InferenceServer:
    with patch("inference.server.load_config", return_value=config):
        with patch("inference.server.grpc.aio.server", return_value=MagicMock()):
            return InferenceServer("cyberverse_config.yaml")


def test_build_plugin_config_passes_root_warmup_to_avatar_plugins():
    config = {
        "inference": {
            "avatar": {
                "runtime": {
                    "cuda_visible_devices": "0,1",
                    "world_size": 2,
                }
            }
        },
        "warmup": {
            "enabled": True,
            "distributed": {"enabled": True, "timeout_s": 30},
        }
    }
    server = _make_server(config)

    plugin_config = server._build_plugin_config(
        "avatar",
        "avatar.flash_head",
        {
            "plugin_class": "pkg.Plugin",
            "device": "cuda:0",
            "compile_model": True,
            "compile_vae": True,
            "dist_worker_main_thread": True,
            "infer_params": {
                "frame_num": 33,
                "motion_frames_latent_num": 2,
                "tgt_fps": 25,
                "sample_rate": 16000,
                "sample_shift": 5,
                "color_correction_strength": 1.0,
                "cached_audio_duration": 8,
                "num_heads": 12,
                "height": 512,
                "width": 512,
            },
        },
    )

    assert plugin_config.plugin_name == "avatar.flash_head"
    assert plugin_config.params == {
        "cuda_visible_devices": "0,1",
        "world_size": 2,
        "device": "cuda:0",
        "compile_model": True,
        "compile_vae": True,
        "dist_worker_main_thread": True,
        "infer_params": {
            "frame_num": 33,
            "motion_frames_latent_num": 2,
            "tgt_fps": 25,
            "sample_rate": 16000,
            "sample_shift": 5,
            "color_correction_strength": 1.0,
            "cached_audio_duration": 8,
            "num_heads": 12,
            "height": 512,
            "width": 512,
        },
    }
    assert plugin_config.shared["warmup"] == config["warmup"]


def test_build_plugin_config_model_values_override_avatar_runtime_defaults():
    config = {
        "inference": {
            "avatar": {
                "runtime": {
                    "cuda_visible_devices": "0,1",
                    "world_size": 2,
                }
            }
        }
    }
    server = _make_server(config)

    plugin_config = server._build_plugin_config(
        "avatar",
        "avatar.live_act",
        {
            "plugin_class": "pkg.Plugin",
            "world_size": 1,
            "compile_wan_model": False,
            "compile_vae_decode": False,
            "dist_worker_main_thread": True,
            "infer_params": {
                "size": "320*480",
                "fps": 20,
                "audio_cfg": 1.0,
            },
        },
    )

    assert plugin_config.params == {
        "cuda_visible_devices": "0,1",
        "world_size": 1,
        "compile_wan_model": False,
        "compile_vae_decode": False,
        "dist_worker_main_thread": True,
        "infer_params": {
            "size": "320*480",
            "fps": 20,
            "audio_cfg": 1.0,
        },
    }


def test_build_plugin_config_does_not_pass_root_warmup_to_non_avatar_plugins():
    config = {
        "inference": {
            "avatar": {
                "runtime": {
                    "cuda_visible_devices": "0,1",
                    "world_size": 2,
                }
            }
        },
        "warmup": {
            "enabled": True,
            "distributed": {"enabled": True, "timeout_s": 30},
        }
    }
    server = _make_server(config)

    plugin_config = server._build_plugin_config(
        "llm",
        "llm.openai",
        {
            "plugin_class": "pkg.Plugin",
            "model": "gpt-4o",
        },
    )

    assert plugin_config.plugin_name == "llm.openai"
    assert plugin_config.params == {"model": "gpt-4o"}
    assert plugin_config.shared == {}


def test_build_plugin_config_passes_omni_models_to_persona_plugins():
    config = {
        "inference": {
            "omni": {
                "qwen_omni": {
                    "plugin_class": "pkg.Qwen",
                    "model": "qwen3.5-omni-flash-realtime",
                }
            },
            "persona": {
                "plugin_class": "pkg.Persona",
                "subagent": {
                    "agent_runtime": "pi",
                    "provider": "qwen",
                    "model": "qwen3.6-plus",
                },
            },
        }
    }
    server = _make_server(config)

    plugin_config = server._build_plugin_config(
        "persona",
        "persona.persona",
        config["inference"]["persona"],
    )

    assert plugin_config.plugin_name == "persona.persona"
    assert plugin_config.params == {
        "subagent": {
            "agent_runtime": "pi",
            "provider": "qwen",
            "model": "qwen3.6-plus",
        }
    }
    assert plugin_config.shared["omni"] == config["inference"]["omni"]
    assert plugin_config.shared["runtime_config"] == config


def test_register_plugins_supports_single_layer_persona_config():
    config = {
        "inference": {
            "persona": {
                "plugin_class": "pkg.Persona",
            }
        }
    }
    server = _make_server(config)

    with patch("inference.server.import_plugin_class", return_value=object):
        server._register_plugins()

    assert "persona.persona" in server.registry.registered_names


def test_register_plugins_keeps_legacy_nested_persona_config():
    config = {
        "inference": {
            "persona": {
                "persona": {
                    "plugin_class": "pkg.Persona",
                    "model_provider": "qwen_omni",
                }
            }
        }
    }
    server = _make_server(config)

    with patch("inference.server.import_plugin_class", return_value=object):
        server._register_plugins()

    assert "persona.persona" in server.registry.registered_names


def test_register_plugins_skips_avatar_when_disabled_but_keeps_voice_plugins():
    config = {
        "inference": {
            "avatar": {
                "enabled": False,
                "default": "flash_head",
                "flash_head": {"plugin_class": "pkg.Avatar"},
            },
            "omni": {
                "default": "qwen_omni",
                "qwen_omni": {"plugin_class": "pkg.Omni"},
            },
        }
    }
    server = _make_server(config)

    with patch("inference.server.import_plugin_class", return_value=object):
        server._register_plugins()

    assert "avatar.flash_head" not in server.registry.registered_names
    assert "omni.qwen_omni" in server.registry.registered_names


@pytest.mark.asyncio
async def test_initialize_configured_plugins_skips_avatar_when_disabled():
    class DummyPlugin:
        async def initialize(self, config):
            self.config = config

    config = {
        "inference": {
            "avatar": {
                "enabled": False,
                "default": "flash_head",
                "flash_head": {"plugin_class": "pkg.Avatar"},
            },
            "tts": {
                "default": "qwen",
                "qwen": {"plugin_class": "pkg.TTS"},
            },
        }
    }
    server = _make_server(config)
    server.registry.register("avatar.flash_head", DummyPlugin)
    server.registry.register("tts.qwen", DummyPlugin)

    await server._initialize_configured_plugins()

    assert "avatar.flash_head" not in server.registry.initialized_names
    assert "tts.qwen" in server.registry.initialized_names


def _make_stoppable_server(events: list[str], shutdown_error: Exception | None = None) -> InferenceServer:
    server = _make_server({"inference": {}})

    async def stop_grpc(grace):
        events.append("grpc")

    async def shutdown_plugins():
        await asyncio.sleep(0)
        events.append("plugins")
        if shutdown_error:
            raise shutdown_error

    server.server.stop = AsyncMock(side_effect=stop_grpc)
    server.registry.shutdown_all = shutdown_plugins
    return server


@pytest.mark.asyncio
async def test_stop_closes_grpc_before_plugins():
    events: list[str] = []
    server = _make_stoppable_server(events)

    await server.stop()

    assert events == ["grpc", "plugins"]


@pytest.mark.asyncio
async def test_stop_shuts_plugins_down_when_grpc_stop_fails():
    events: list[str] = []
    server = _make_stoppable_server(events)
    server.server.stop = AsyncMock(side_effect=RuntimeError("boom"))

    with pytest.raises(RuntimeError, match="boom"):
        await server.stop()

    assert events == ["plugins"]


@pytest.mark.asyncio
async def test_stop_closes_grpc_when_a_plugin_fails_on_rank_zero(monkeypatch):
    monkeypatch.setenv("WORLD_SIZE", "2")
    monkeypatch.setenv("RANK", "0")
    events: list[str] = []
    server = _make_stoppable_server(events, RuntimeError("boom"))

    with pytest.raises(RuntimeError, match="boom"):
        await server.stop()

    assert events == ["plugins", "grpc"]


@pytest.mark.asyncio
async def test_stop_releases_worker_rank_when_a_plugin_fails(monkeypatch):
    monkeypatch.setenv("WORLD_SIZE", "2")
    monkeypatch.setenv("RANK", "1")
    server = _make_stoppable_server([], RuntimeError("boom"))

    with pytest.raises(RuntimeError, match="boom"):
        await server.stop()

    assert server._worker_stop.is_set()


@pytest.mark.asyncio
async def test_second_stop_waits_for_the_first():
    events: list[str] = []
    server = _make_stoppable_server(events)

    first = asyncio.create_task(server.stop())
    await asyncio.sleep(0)
    await server.stop()

    assert "plugins" in events
    await first
