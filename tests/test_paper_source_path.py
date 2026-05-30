from pathlib import Path

from scripts.verify_paper_source import PAPER_NAME, paper_path, verify


def test_paper_path_resolves_under_workspace_papers(tmp_path, monkeypatch):
    monkeypatch.setenv("ALLGAITS_WORKSPACE_ROOT", str(tmp_path))
    assert paper_path(tmp_path) == tmp_path / "papers" / PAPER_NAME


def test_verify_handles_missing_pdf(tmp_path, monkeypatch):
    monkeypatch.setenv("ALLGAITS_WORKSPACE_ROOT", str(tmp_path))
    payload = verify(tmp_path)
    assert payload["exists"] is False
    assert payload["size_bytes"] is None
    assert payload["sha256"] is None
    assert payload["page_count_if_available"] is None


def test_verify_reports_existing_pdf_metadata(tmp_path, monkeypatch):
    monkeypatch.setenv("ALLGAITS_WORKSPACE_ROOT", str(tmp_path))
    path = tmp_path / "papers" / PAPER_NAME
    path.parent.mkdir(parents=True)
    path.write_bytes(b"%PDF-1.5\n1 0 obj << /Type /Page >> endobj\n")
    payload = verify(tmp_path)
    assert payload["exists"] is True
    assert payload["path"] == str(path)
    assert payload["size_bytes"] == path.stat().st_size
    assert len(payload["sha256"]) == 64
    assert payload["page_count_if_available"] == 1
