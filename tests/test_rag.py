"""Basic tests for RAG module."""
import pytest
import numpy as np
from app.rag import chunk, select


def test_chunk():
    text = "This is a test sentence. " * 50
    chunks = chunk(text, size=100, overlap=20)
    assert len(chunks) > 1
    assert all(isinstance(c, str) for c in chunks)


def test_select_empty_docs():
    result = select("query", [])
    assert result == []


def test_select_with_docs():
    docs = ["Artificial intelligence (AI) is intelligence demonstrated by machines.",
            "Machine learning is a subset of AI."]
    result = select("AI", docs, k=2)
    assert isinstance(result, list)
    assert len(result) == 2