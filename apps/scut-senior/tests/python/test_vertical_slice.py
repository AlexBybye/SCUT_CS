from __future__ import annotations

import os

import pytest
from fastapi.testclient import TestClient

from scut_senior_api.config import Settings
from scut_senior_api.main import create_app
from scut_senior_api.config import UnsafeRuntimeConfiguration


@pytest.mark.parametrize("mode", [
    {"identity_mode": "mock"}, {"storage_mode": "sqlite_mock"},
    {"model_mode": "mock"}, {"retrieval_mode": "fixture"},
])
def test_removed_modes_fail_closed(tmp_path, mode):
    settings = Settings(app_env="test", database_path=tmp_path / "auth.db",
                        github_client_id="test", github_client_secret="test",
                        github_callback_url="https://testserver/api/v1/auth/github/callback",
                        post_login_redirect_url="https://testserver/",
                        zhipu_api_key="test-only", **mode)
    with pytest.raises(UnsafeRuntimeConfiguration):
        create_app(settings)
    assert not settings.database_path.exists()


def test_missing_configuration_never_creates_a_local_user(tmp_path):
    with pytest.raises(UnsafeRuntimeConfiguration, match="OAuth"):
        create_app(Settings(database_path=tmp_path / "auth.db"))



from scut_senior_api.ports import RetrievedSource

def workflow_request(conversation_id: str) -> dict[str, object]:
    return {
        "workflow_type": "knowledge_qa",
        "course_scope": "single",
        "course_id": "linear_algebra",
        "allowed_course_ids": [],
        "conversation_id": conversation_id,
        "model_source": "platform_default",
        "provider_id": os.environ["SCUT_SENIOR_TEST_PROVIDER"],
        "model_id": os.environ["SCUT_SENIOR_TEST_MODEL"],
        "user_input": "请解释矩阵的秩",
        "answer_mode": "detailed",
        "tone": "teaching_assistant",
        "persona_enhancement": "standard",
        "knowledge_scope": "course_first",
        "include_bilibili_resources": True,
        "context_refs": [],
        "attachments": [],
        "workflow_payload": {"question": "请解释矩阵的秩"},
    }


@pytest.fixture
def live_client():
    if os.getenv("SCUT_SENIOR_RUN_LIVE_TESTS") != "1":
        pytest.skip("Requires explicit live model spending and account history writes")
    from scut_senior_api.auth import SESSION_COOKIE_NAME
    from scut_senior_api.eval_runner import _principal

    app = create_app(Settings.from_env())
    _principal(app)
    client = TestClient(app, base_url="https://testserver")
    client.cookies.set(SESSION_COOKIE_NAME, os.environ["SCUT_SENIOR_EVAL_SESSION_TOKEN"])
    return client


def test_course_only_never_returns_bilibili_search_link(live_client):
    client = live_client
    conversation = client.post(
        "/api/v1/conversations", json={"course_id": "linear_algebra"}
    ).json()
    request = workflow_request(conversation["conversation_id"])
    request["knowledge_scope"] = "course_only"
    request["include_bilibili_resources"] = True

    result = client.post("/api/v1/workflow-runs", json=request)

    assert result.status_code == 201
    assert result.json()["external_resources"] == []
    bilibili_event = next(
        event
        for event in result.json()["trace"]
        if event["node"] == "bilibili_link_discovery"
    )
    assert bilibili_event["status"] == "skipped"


def test_bilibili_discovery_failure_does_not_block_the_main_answer(live_client):
    client = live_client
    app = client.app
    conversation = client.post(
        "/api/v1/conversations", json={"course_id": "linear_algebra"}
    ).json()

    class FailingDiscovery:
        def discover(self, **_: object):
            raise RuntimeError("private Bilibili adapter detail")

    app.state.service.resources = FailingDiscovery()
    response = client.post(
        "/api/v1/workflow-runs",
        json=workflow_request(conversation["conversation_id"]),
    )

    assert response.status_code == 201
    assert response.json()["answer_status"] == "answered"
    assert response.json()["citations"]
    assert response.json()["external_resources"] == []
    event = next(
        item
        for item in response.json()["trace"]
        if item["node"] == "bilibili_link_discovery"
    )
    assert event["status"] == "failed"
    assert event["result"] == {
        "failure_code": "bilibili_link_discovery_failed",
        "external_resources_separate": True,
    }
    assert "private Bilibili adapter detail" not in response.text


def test_unconfirmed_capabilities_fail_closed(tmp_path):
    settings = Settings(app_env="test", database_path=tmp_path / "closed.db",
                        github_client_id="test", github_client_secret="test",
                        github_callback_url="https://testserver/api/v1/auth/github/callback",
                        post_login_redirect_url="https://testserver/",
                        zhipu_api_key="test-only")
    client = TestClient(create_app(settings))
    request = {}
    request["model_source"] = "user_key"
    request["provider_id"] = "unconfirmed-provider"

    result = client.post("/api/v1/workflow-runs", json=request)

    assert result.status_code == 401
    assert result.json()["error"]["code"] == "auth_required"


def test_non_active_course_stays_closed(tmp_path):
    from scut_senior_api.adapters.local_corpus import LocalCorpusRetrievalGateway
    from scut_senior_api.ports import CapabilityUnavailable
    with pytest.raises(CapabilityUnavailable):
        LocalCorpusRetrievalGateway(tmp_path).is_course_available("probability_theory")


def test_source_authorization_guard_runs_before_model_call():
    from scut_senior_api.runtime.retrieval import _assert_authorized_sources, ContractConflict

    sources = [
                RetrievedSource(
                    chunk_id="cross-course:p1:c01",
                    course_id="probability_theory",
                    source_id="cross-course",
                    source_title="不应进入模型的越权来源",
                    text="不应发送给模型",
                    locator_type="page",
                    locator_start=1,
                    locator_end=1,
                    question_id=None,
                    heading_path=(),
                )
    ]
    with pytest.raises(ContractConflict, match="source authorization guard"):
        _assert_authorized_sources(sources, ["linear_algebra"])
