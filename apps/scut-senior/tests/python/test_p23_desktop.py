"""Regression tests for desktop P23 authorization and per-turn accounting."""
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

from scut_senior_api.config import Settings
from scut_senior_api.contracts import AnswerBlock, TraceSafeResult
from scut_senior_api.eval_runner import _extract_runtime_metrics
from scut_senior_api.main import create_app

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.desktop.p23 import DesktopEvaluation


def test_metric_allows_no_repository_text():
    item = SimpleNamespace(
        trace=[SimpleNamespace(node="zhipu_model", result=TraceSafeResult(), duration_ms=12)],
        citations=[], repository_answer=None,
        answer_blocks=[AnswerBlock(type="general", content="abc")],
    )
    assert _extract_runtime_metrics(item)["answer_char_count"] == 3
    item.answer_blocks = []
    assert _extract_runtime_metrics(item)["answer_char_count"] == 0


def test_desktop_grant_is_required_and_single_use(tmp_path):
    job = DesktopEvaluation(tmp_path)
    grant = job.grant
    assert not job.claim("") and not job.claim("wrong")
    assert job.claim(grant) and not job.claim(grant)
    assert job.browser_url("https://example.com") == "https://example.com"
    with pytest.raises(ValueError):
        DesktopEvaluation(tmp_path, model="invalid")


def test_desktop_route_requires_login_and_explicit_opt_in(tmp_path):
    url = "https://example.com"
    config = Settings(app_env="test", database_path=tmp_path / "host.db",
                      github_client_id="id", github_client_secret="unused",
                      github_callback_url=url + "/api/v1/auth/github/callback",
                      post_login_redirect_url=url + "/", model_mode="byok_only",
                      byok_master_key="AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=")
    job = DesktopEvaluation(tmp_path)
    for host, status in [(None, 405), (job, 401)]:
        app = create_app(config, desktop_evaluation=host)
        response = TestClient(app, base_url=url).post(
            "/api/v1/desktop/p23", headers={"Origin": url, "X-P23-Request": job.grant})
        if host is None:
            assert response.status_code in (404, 405)
        else:
            assert response.status_code == status
    assert job.grant is not None
