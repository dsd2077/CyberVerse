import json

import pytest

from inference.core.types import ToolCall
from inference.memory import RECALL_TOOL, SupermemoryProvider, open_memory


@pytest.mark.parametrize("config", [{}, {"pipeline": {"memory": {"enabled": False}}}])
async def test_no_memory_by_default_even_with_credentials(config, monkeypatch):
    monkeypatch.setenv("SUPERMEMORY_API_KEY", "test-key")
    async with open_memory(config, namespace="character_1") as memory:
        assert memory is None


async def test_other_provider_never_sends_conversations_to_supermemory():
    config = {"pipeline": {"memory": {"enabled": True, "provider": "other"}}}
    with pytest.raises(ValueError):
        async with open_memory(config, namespace="alice:coach"):
            pytest.fail("Unexpected provider")


@pytest.fixture
async def backend():
    # Use the published SDK and replace only the network transport.
    sdk = pytest.importorskip("supermemory")
    import httpx

    requests = []
    replies = []

    def handle(request):
        assert request.method == "POST"
        assert request.headers["Authorization"] == "Bearer test-key"
        requests.append((request.url.path, json.loads(request.content)))
        return httpx.Response(200, json=replies.pop(0))

    async with (
        httpx.AsyncClient(transport=httpx.MockTransport(handle)) as http,
        sdk.AsyncSupermemory(api_key="test-key", http_client=http) as client,
    ):
        yield client, requests, replies


async def test_selected_profile_returns_only_fact_text(backend):
    client, requests, replies = backend
    memory = SupermemoryProvider("alice:coach", client=client)
    fact = {"id": "m1", "memory": "Prefers swimming"}
    replies.append({"profile": {"static": [fact], "dynamic": [], "buckets": {"sport": [fact]}}})
    assert await memory.profile(buckets=["sport"]) == {
        "static": ["Prefers swimming"],
        "dynamic": [],
        "buckets": {"sport": ["Prefers swimming"]},
    }
    assert requests == [("/ns/alice:coach/profile", {"buckets": ["sport"]})]


async def test_recall_tool_broadens_search_in_the_same_namespace(backend):
    client, requests, replies = backend
    memory = SupermemoryProvider("alice:coach", client=client)
    fact = {
        "id": "m2",
        "memory": "Prefers swimming",
        "included": {
            "related": {"parents": [{"memory": "Used to run"}], "children": [], "siblings": []}
        },
    }
    replies.extend(
        [
            {"results": [fact], "searchTime": 1},
            {"results": [{"id": "d1", "chunk": "We planned a pool day."}], "searchTime": 1},
        ]
    )
    assert await memory.recall("exercise") == [
        {"memory": "Prefers swimming", "related": {"parents": ["Used to run"]}}
    ]
    call = ToolCall(id="call_1", name=RECALL_TOOL.name, arguments={"query": "pool"})
    result = await memory.recall_tool(call)
    assert (result.id, result.name) == ("call_1", "recall")
    assert result.result == {"ok": True, "results": [{"chunk": "We planned a pool day."}]}
    (first_path, hook), (second_path, tool) = requests
    assert first_path == second_path == "/ns/alice:coach/search"
    assert (hook["searchMode"], hook["limit"]) == ("memories", 5)
    assert (tool["searchMode"], tool["limit"]) == ("hybrid", 10)
    assert hook["threshold"] == tool["threshold"] == 0.3
    assert hook["include"] == tool["include"] == {"related": True}


async def test_model_cannot_override_scope_or_send_blank_queries(backend):
    client, requests, _ = backend
    memory = SupermemoryProvider("alice:coach", client=client)
    for args in ({"query": "coffee", "namespace": "bob:coach"}, {"query": " "}):
        result = await memory.recall_tool(ToolCall(id="1", name="recall", arguments=args))
        assert result.result["ok"] is False
    with pytest.raises(ValueError):
        SupermemoryProvider("../bob", client=client)
    assert not requests


async def test_ingest_only_appends_the_completed_turn_to_the_session(backend):
    client, requests, replies = backend
    memory = SupermemoryProvider("alice:coach", client=client)
    for user, reply in [("I like tea.", "Got it."), ("Green tea.", "Noted.")]:
        replies.append({"id": "chat_1", "status": "queued"})
        source = await memory.ingest(
            session_id="chat_1", user_message=user, assistant_message=reply
        )
        assert source == "chat_1"
    with pytest.raises(ValueError):
        await memory.ingest(session_id="chat_1", user_message="More?", assistant_message="")
    assert [path for path, _ in requests] == ["/ns/alice:coach/document"] * 2
    assert [body["id"] for _, body in requests] == ["chat_1", "chat_1"]
    assert requests[1][1]["content"] == "user: Green tea.\nassistant: Noted."
    assert requests[1][1]["taskType"] == "memory"
