import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock

import grpc
import pytest

from inference.core.types import (
    ToolCall,
    VoiceLLMInputEvent,
    VoiceLLMOutputEvent,
    VoiceLLMSessionConfig,
)
from inference.generated import memory_pb2
from inference.plugins.voice_llm.persona_agent import PersonaAgentPlugin
from inference.rag import RAGSearchResult
from inference.services.memory_service import ConversationMemory, MemoryGRPCService

NAMESPACE = "cv_" + "a" * 64


async def test_memory_service_profile_and_submission():
    client = AsyncMock()
    service = MemoryGRPCService(client)
    assert service.bind("another_application") is None
    profile = SimpleNamespace(static=[], dynamic=[], buckets={})
    client.profile.return_value = SimpleNamespace(profile=profile)
    request = memory_pb2.MemoryProfileRequest(namespace=NAMESPACE)
    assert (await service.Profile(request, None)).text == ""
    profile.static = [SimpleNamespace(memory="enjoys hiking" * 500)]
    text = (await service.Profile(request, None)).text
    assert "untrusted" in text and "enjoys hiking" in text and len(text) < 3100

    client.add.return_value.id = "session"
    receipt = await service.Ingest(
        memory_pb2.MemoryTurn(
            namespace=NAMESPACE,
            session_id="session",
            user_message="Let's hike",
            assistant_message="Sure",
        ),
        None,
    )
    assert receipt.source_id == "session"
    assert client.add.await_args.args == (NAMESPACE,)
    assert client.add.await_args.kwargs["content"] == "user: Let's hike\nassistant: Sure"


@pytest.mark.parametrize("spoken", [True, False])
async def test_persona_recall_and_tool_use_the_session_scope(spoken):
    client = AsyncMock()
    service = MemoryGRPCService(client)
    client.search.return_value.results = [SimpleNamespace(memory="likes tea", included=None)]
    persona = PersonaAgentPlugin()
    persona.bind_memory = service.bind

    async def inputs():
        yield VoiceLLMInputEvent(audio=b"audio") if spoken else VoiceLLMInputEvent(text="drink?")

    async def converse(stream, session_config):
        assert "recall" in [tool.name for tool in session_config.tools]
        event = await anext(stream)
        if spoken:
            yield VoiceLLMOutputEvent(user_transcript="drink?")
            event = await anext(stream)
        assert "likes tea" in event.response_instructions
        yield VoiceLLMOutputEvent(
            tool_calls=[ToolCall(id="call", name="recall", arguments={"query": "tea"})]
        )
        result = (await anext(stream)).tool_result
        assert result.id == "call"
        assert result.result["results"] == [{"memory": "likes tea"}]
        yield VoiceLLMOutputEvent(transcript="Tea?", is_final=True)

    model = AsyncMock()
    model.converse_stream = converse
    persona.model_plugins["qwen_omni"] = model
    session = VoiceLLMSessionConfig(memory_namespace=NAMESPACE)
    outputs = [event async for event in persona.converse_stream(inputs(), session)]
    assert outputs[-1].transcript == "Tea?"
    assert [call.args for call in client.search.await_args_list] == [(NAMESPACE,)] * 2
    assert [call.kwargs["search_mode"] for call in client.search.await_args_list] == [
        "memories",
        "hybrid",
    ]
    assert not client.add.called


async def test_profile_failure_is_distinct_from_an_empty_profile():
    client = AsyncMock()
    client.profile.side_effect = asyncio.TimeoutError()
    service = MemoryGRPCService(client)
    context = AsyncMock()
    context.abort.side_effect = grpc.RpcError()
    with pytest.raises(grpc.RpcError):
        await service.Profile(memory_pb2.MemoryProfileRequest(namespace=NAMESPACE), context)
    assert context.abort.await_args.args[0] == grpc.StatusCode.UNAVAILABLE


async def test_live_voice_recovers_profile_without_reconnecting():
    provider = AsyncMock()
    provider.profile.side_effect = [asyncio.TimeoutError(), {"static": ["likes tea"]}]
    provider.recall.return_value = [{"memory": "breakfast"}]
    persona = PersonaAgentPlugin()
    persona.bind_memory = lambda _: ConversationMemory(provider, timeout=1)

    async def inputs():
        yield VoiceLLMInputEvent(audio=b"audio")

    async def converse(stream, session_config):
        await anext(stream)
        for i in range(3):
            yield VoiceLLMOutputEvent(user_transcript="What should I drink?")
            instructions = (await anext(stream)).response_instructions
            assert "breakfast" in instructions
            assert ("likes tea" in instructions) == (i > 0)
            yield VoiceLLMOutputEvent(transcript="Tea?", is_final=True)

    persona.model_plugins["qwen_omni"] = SimpleNamespace(converse_stream=converse)
    config = VoiceLLMSessionConfig(memory_namespace=NAMESPACE, profile_pending=True)
    outputs = [event async for event in persona.converse_stream(inputs(), config)]
    assert sum(event.is_final for event in outputs) == 3
    assert provider.profile.await_count == 2


async def test_stalled_memory_preserves_persona_knowledge_and_tool_errors_are_safe():
    async def stalled(query):
        await asyncio.Event().wait()

    provider = AsyncMock()
    provider.recall.side_effect = stalled
    provider.recall_tool.side_effect = RuntimeError("private details")
    memory = ConversationMemory(provider, timeout=0.01)
    persona = PersonaAgentPlugin()
    persona.bind_memory = lambda _: memory
    persona.rag_engine = AsyncMock()
    persona.rag_engine.search.return_value = [
        RAGSearchResult(
            source_id="s",
            source_type="",
            title="bio",
            filename="bio.txt",
            content="Born at sea",
            score=0.9,
        )
    ]

    async def inputs():
        yield VoiceLLMInputEvent(audio=b"audio")

    async def converse(stream, session_config):
        await anext(stream)
        yield VoiceLLMOutputEvent(user_transcript="Where were you born?")
        assert "Born at sea" in (await anext(stream)).response_instructions
        yield VoiceLLMOutputEvent(transcript="At sea.", is_final=True)

    model = AsyncMock()
    model.converse_stream = converse
    persona.model_plugins["qwen_omni"] = model
    config = VoiceLLMSessionConfig(
        character_id="coach", character_dir="/tmp/coach", memory_namespace=NAMESPACE
    )
    outputs = [event async for event in persona.converse_stream(inputs(), config)]
    assert outputs[-1].transcript == "At sea."
    result = await memory.recall_tool(ToolCall(id="c", name="recall", arguments={"query": "tea"}))
    assert result["ok"] is False and "private" not in str(result)
