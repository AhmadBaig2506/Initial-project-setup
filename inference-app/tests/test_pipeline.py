"""Offline tests: no network access or model file required."""

from unittest.mock import MagicMock, patch

import pytest

import extract
import agent
import prompts
import pipeline
from extract import chunk_text
from rank import rank_chunks, tokenize


def make_doc(text, title="Doc", url="https://example.com"):
    return {"source_id": 1, "chunk_id": 0, "title": title,
            "url": url, "text": text}


# --- chunking ---------------------------------------------------------

def test_chunk_text_overlap():
    words = [f"w{i}" for i in range(500)]
    chunks = chunk_text(" ".join(words), chunk_size=200, overlap=40)

    assert len(chunks) == 3
    assert chunks[0].split()[-40:] == chunks[1].split()[:40]
    assert chunks[-1].split()[-1] == "w499"


def test_chunk_text_short_and_empty():
    assert chunk_text("one two three") == ["one two three"]
    assert chunk_text("") == []


@pytest.mark.parametrize("size,overlap", [(0, 0), (10, 10), (10, -1)])
def test_chunk_text_invalid(size, overlap):
    with pytest.raises(ValueError):
        chunk_text("text", chunk_size=size, overlap=overlap)


# --- ranking ----------------------------------------------------------

def test_tokenize():
    assert tokenize("Sleep-Apnea, CAUSES!") == ["sleep", "apnea", "causes"]


def test_rank_chunks_orders_by_relevance():
    docs = [
        make_doc("cats like milk and sleeping in the sun"),
        make_doc("sleep apnea is caused by airway collapse"),
        make_doc("the stock market rose today"),
    ]

    ranked = rank_chunks("what causes sleep apnea", docs, top_k=2)

    assert len(ranked) == 2
    assert "apnea" in ranked[0]["text"]
    assert ranked[0]["score"] >= ranked[1]["score"]
    assert "score" not in docs[0]  # inputs are not mutated


def test_rank_chunks_validation():
    assert rank_chunks("q", []) == []

    with pytest.raises(ValueError):
        rank_chunks(" ", [make_doc("x")])

    with pytest.raises(ValueError):
        rank_chunks("q", [make_doc("x")], top_k=0)


# --- extraction (mocked HTTP) -----------------------------------------

def fake_response(content_type="text/html", body="<html></html>"):
    response = MagicMock()
    response.headers = {"Content-Type": content_type}
    response.text = body
    response.content = body.encode()
    return response


def test_extract_skips_non_html():
    with patch.object(extract.requests, "get",
                      return_value=fake_response("application/pdf")):
        assert extract.extract_webpage("https://example.com/a.pdf") is None


def test_process_search_results_keeps_order():
    results = [
        {"title": "A", "url": "https://a.com", "snippet": ""},
        {"title": "B", "url": "https://b.com", "snippet": ""},
        {"title": "C", "url": "https://c.com", "snippet": ""},
    ]
    texts = {"https://a.com": "alpha text",
             "https://b.com": None,
             "https://c.com": "gamma text"}

    with patch.object(extract, "extract_webpage", side_effect=texts.get):
        docs = extract.process_search_results(results)

    assert [d["title"] for d in docs] == ["A", "C"]
    assert [d["source_id"] for d in docs] == [1, 3]


# --- prompt (prompts.py) --------------------------------------------

def test_build_messages_numbers_sources():
    passages = [make_doc("first text", title="First"),
                make_doc("second text", title="Second")]

    messages = prompts.build_messages("Why?", passages)

    assert [m["role"] for m in messages] == ["system", "user"]
    assert "[1] First" in messages[1]["content"]
    assert "[2] Second" in messages[1]["content"]
    assert messages[1]["content"].endswith("Question: Why?")


def test_build_messages_truncates_long_passages():
    passages = [make_doc("word " * 5000) for _ in range(10)]

    user = prompts.build_messages("Why?", passages)[1]["content"]

    assert user.count("word") <= prompts.MAX_TOTAL_WORDS


def test_normalize_refusal():
    paraphrase = "The provided sources do not contain information about this."
    assert prompts.normalize_refusal(paraphrase) == prompts.REFUSAL
    cited = "The sources do not say when, but it is iron [2]."
    assert prompts.normalize_refusal(cited) == cited


# --- agent retry loop (stub model, mocked retrieval) -----------------

class StubServer:
    def __init__(self, replies):
        self.replies = list(replies)

    def chat(self, messages, max_tokens=320):
        return self.replies.pop(0), {"latency_s": 0.01}


def fake_retrieval(query):
    ranked = [{**make_doc(f"chunk {i} about {query}"), "rank": i, "score": 1.0 / i}
              for i in range(1, 21)]
    return agent.Retrieval(query=query, sources=[], ranked=ranked)


def test_research_answers_first_try():
    with patch.object(agent, "retrieve", side_effect=lambda q, **k: fake_retrieval(q)):
        trace = agent.research("why?", StubServer(["Because [1]."]), agentic=True)

    assert len(trace["steps"]) == 1
    assert trace["final"]["answer"] == "Because [1]."


def test_research_retry_loop():
    replies = [prompts.REFUSAL, prompts.REFUSAL, "Found it [2]."]
    with patch.object(agent, "retrieve", side_effect=lambda q, **k: fake_retrieval(q)):
        trace = agent.research("How do submarines dive?", StubServer(replies), agentic=True)

    assert [s["ranks"] for s in trace["steps"]] == [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [1, 2, 3, 4, 5]]
    assert trace["retrievals"][1].query == "submarines dive"
    assert not trace["final"]["refused"]
