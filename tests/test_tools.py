"""Basic tests for tools (config-dependent, skip if no API keys)."""
import os
import pytest

from app.tools import web_search, credibility


@pytest.mark.skipif(
    not os.getenv("TAVILY_API_KEY") or os.getenv("TAVILY_API_KEY", "").startswith("your_"),
    reason="TAVILY_API_KEY not set with real value",
)
def test_web_search_returns_results():
    results, credits = web_search("artificial intelligence", max_results=2)
    assert isinstance(results, list)
    assert credits > 0


def test_credibility_trusted():
    cred = credibility("https://arxiv.org/abs/1234.5678")
    assert cred > 0.5


def test_credibility_low_trust():
    cred = credibility("https://reddit.com/r/test")
    assert cred < 0.5