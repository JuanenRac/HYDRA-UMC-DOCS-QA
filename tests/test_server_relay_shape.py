# =============================================================================
# HYDRA-UMC-DOCS-QA - tests/test_server_relay_shape.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""The answer of `GET /query` keeps the fields that HYDRA-UMC-SERVER reads when it relays a question of the Help (its `GET /api/docs/search`).

The server rebuilds the answer into a closed shape of its own contract and refuses anything that does not look like this one, so a change of these field names or types
here would turn every search of the Help into an error. The checks below are the part of that contract that this service owns.
"""
from __future__ import annotations

import json
import threading
import urllib.parse
import urllib.request
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from hydra_umc_docs_qa.api import DocsQaServer, build_server_index

MAX_TOP_K_OF_THE_SERVER = 20


def _manual(tmp_path: Path) -> Path:
    doc = tmp_path / "manual.md"
    doc.write_text(
        "# CAN Bus Wiring\n"
        "Twisted pair CAN bus wiring needs 120 ohm termination at both ends. Keep the stubs short.\n"
        "# Firmware Flashing\n"
        "Flash URTC firmware over the CAN bus using URTC-FLASHER.\n",
        encoding="utf-8",
    )
    return doc


@contextmanager
def _running(docs: list[Path]) -> Iterator[str]:
    index, ingested, rejected = build_server_index(docs)
    server = DocsQaServer(("127.0.0.1", 0), index, ingested, rejected)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)


def _ask(base: str, question: str, **extra: str) -> dict:
    query = urllib.parse.urlencode({"q": question, **extra})
    with urllib.request.urlopen(f"{base}/query?{query}", timeout=5) as response:
        assert response.status == 200
        return json.loads(response.read())


def test_an_answer_carries_every_field_the_server_reads(tmp_path: Path) -> None:
    with _running([_manual(tmp_path)]) as base:
        body = _ask(base, "CAN bus termination", extractive="1", top_k="3")
    assert isinstance(body["answerable"], bool) and body["answerable"] is True
    assert isinstance(body["question"], str)
    assert isinstance(body["results"], list) and 1 <= len(body["results"]) <= 3
    for item in body["results"]:
        assert isinstance(item["citation"], str) and "#" in item["citation"]
        assert isinstance(item["score"], (int, float)) and isinstance(item["coverage"], (int, float))
        chunk = item["chunk"]
        assert all(isinstance(chunk[key], str) for key in ("source", "heading", "text"))
        assert isinstance(item["answer"], str) and item["answer"]
    corpus = body["corpus"]
    assert isinstance(corpus["signed"], bool)
    assert corpus["release"] is None or isinstance(corpus["release"], str)
    assert isinstance(corpus["builtAtMs"], int)


def test_the_citation_names_the_document_and_the_section_and_the_hash_of_the_file(tmp_path: Path) -> None:
    with _running([_manual(tmp_path)]) as base:
        item = _ask(base, "firmware flashing")["results"][0]
    source, _, rest = item["citation"].partition("#")
    index, _, digest = rest.partition("@")
    assert source.endswith("manual.md")
    assert index.isdigit()
    assert len(digest) == 64 and set(digest) <= set("0123456789abcdef")


def test_a_question_nothing_answers_is_not_answerable_with_no_section_and_a_reason(tmp_path: Path) -> None:
    with _running([_manual(tmp_path)]) as base:
        body = _ask(base, "quantum entanglement lasagna")
    assert body["results"] == []
    assert body["answerable"] is False
    assert isinstance(body["reason"], str) and body["reason"]


def test_a_section_the_server_would_cut_is_still_one_piece_of_the_document(tmp_path: Path) -> None:
    doc = tmp_path / "long.md"
    doc.write_text("# Long Section\n" + ("CAN bus wiring needs termination. " * 400), encoding="utf-8")
    with _running([doc]) as base:
        item = _ask(base, "CAN bus termination")["results"][0]
    # the server keeps the first 4000 characters of a text and says nothing is generated: the text must be the section itself
    assert item["chunk"]["text"].startswith("CAN bus wiring needs termination.")
    assert len(item["chunk"]["text"]) > 4000


def test_the_number_of_sections_the_server_asks_for_is_taken(tmp_path: Path) -> None:
    sections = "".join(f"# Section {n}\nCAN bus wiring note {n} about termination.\n" for n in range(30))
    doc = tmp_path / "many.md"
    doc.write_text(sections, encoding="utf-8")
    with _running([doc]) as base:
        for wanted in (1, 5, MAX_TOP_K_OF_THE_SERVER):
            assert len(_ask(base, "CAN bus termination", top_k=str(wanted))["results"]) == wanted
