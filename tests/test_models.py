"""Basic tests for data models."""
import pytest
from app.models import SubTask, Plan, Claim, Extraction, Finding, Verification, Conflict


def test_subtask():
    st = SubTask(id="r1", query="test query", purpose="test purpose")
    assert st.id == "r1"
    assert st.query == "test query"
    assert st.purpose == "test purpose"


def test_plan():
    st = SubTask(id="r1", query="q", purpose="p")
    plan = Plan(objective="obj", subtasks=[st])
    assert len(plan.subtasks) == 1


def test_claim():
    claim = Claim(statement="test claim", quote="test quote")
    assert claim.statement == "test claim"
    assert claim.quote == "test quote"


def test_extraction():
    ext = Extraction(claims=[Claim(statement="c", quote="q")])
    assert len(ext.claims) == 1


def test_finding():
    finding = Finding(
        task_id="r1", url="http://example.com", title="Example",
        statement="stmt", quote="q", credibility=0.9,
    )
    assert finding.task_id == "r1"
    assert finding.url == "http://example.com"
    assert finding.credibility == 0.9


def test_verification():
    v = Verification(corroborated=["c1"], conflicts=[], gaps=[])
    assert v.corroborated == ["c1"]
    assert v.conflicts == []
    assert v.gaps == []


def test_conflict():
    c = Conflict(topic="topic", source_ids=[1, 2], explanation="expl")
    assert c.topic == "topic"
    assert c.source_ids == [1, 2]
    assert c.explanation == "expl"