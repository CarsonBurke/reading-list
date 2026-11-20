import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import alphaxiv  # noqa: E402


def test_assignments_parse_json_and_collect_repeats():
    assert alphaxiv.parse_assignments(["limit=50", "q=hello world", "k=a", "k=b", "flag=true"]) == {
        "limit": 50, "q": "hello world", "k": ["a", "b"], "flag": True,
    }


def test_assignments_reject_missing_equals():
    with pytest.raises(ValueError):
        alphaxiv.parse_assignments(["oops"])


def test_paper_ref_wraps_bare_ids_only():
    assert alphaxiv.paper_ref("2510.12345") == "https://arxiv.org/abs/2510.12345"
    assert alphaxiv.paper_ref("https://www.alphaxiv.org/abs/2510.12345") == "https://www.alphaxiv.org/abs/2510.12345"


def test_commands_map_to_server_tools():
    p = alphaxiv.build_parser()
    name, args = alphaxiv.arguments_for(p.parse_args(
        ["discover", "--question", "q", "--keywords", "a", "b", "c", "--after", "2025-11-01"]))
    assert name == "discover_papers"
    assert args == {"question": "q", "keywords": ["a", "b", "c"], "difficulty": 7, "published_after": "2025-11-01"}
    assert alphaxiv.arguments_for(p.parse_args(["paper", "2510.1", "--full"])) == (
        "get_paper_content", {"url": "https://arxiv.org/abs/2510.1", "fullText": True})
    assert alphaxiv.arguments_for(p.parse_args(["ask", "2510.1", "q1", "q2"])) == (
        "answer_pdf_queries", {"paper": "2510.1", "queries": ["q1", "q2"]})
    assert alphaxiv.arguments_for(p.parse_args(["call", "get_hot_feed", "limit=5", "--json", '{"x": 1}'])) == (
        "get_hot_feed", {"x": 1, "limit": 5})


def test_token_storage_roundtrip(tmp_path):
    import asyncio
    from mcp.shared.auth import OAuthToken

    store = alphaxiv.FileTokenStorage(tmp_path / "o.json")
    assert asyncio.run(store.get_tokens()) is None
    asyncio.run(store.set_tokens(OAuthToken(access_token="t", token_type="Bearer", refresh_token="r")))
    assert asyncio.run(store.get_tokens()).refresh_token == "r"
    assert oct((tmp_path / "o.json").stat().st_mode & 0o777) == "0o600"


def test_missing_auth_is_reported_without_network(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("ALPHAXIV_API_KEY", raising=False)
    monkeypatch.setattr(alphaxiv, "KEY_PATH", tmp_path / "none")
    monkeypatch.setattr(alphaxiv, "OAUTH_PATH", tmp_path / "none.json")
    assert alphaxiv.main(["tools"]) == 2
    assert "login required" in capsys.readouterr().err
