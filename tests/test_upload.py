from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_upload_invalid_pdf_returns_400(tmp_path) -> None:
    pdf_path = tmp_path / "invalid.pdf"
    pdf_path.write_bytes(b"%PDF-1.4\n%EOF")

    with open(pdf_path, "rb") as f:
        response = client.post(
            "/upload",
            files={"file": ("invalid.pdf", f, "application/pdf")},
        )

    assert response.status_code == 400
    assert "Invalid or corrupted PDF file" in response.json()["detail"]


def test_upload_non_pdf_returns_400(tmp_path) -> None:
    txt_path = tmp_path / "test.txt"
    txt_path.write_text("hello world")

    with open(txt_path, "rb") as f:
        response = client.post(
            "/upload",
            files={"file": ("test.txt", f, "text/plain")},
        )

    assert response.status_code == 400
    assert response.json() == {"detail": "File must be a PDF"}


def test_upload_pdf_success_with_mock(tmp_path, monkeypatch) -> None:
    def fake_extract_text_from_pdf(_: str) -> str:
        return "This is extracted text from a valid PDF."

    monkeypatch.setattr(
        "app.api.routes.upload.extract_text_from_pdf",
        fake_extract_text_from_pdf,
    )

    pdf_path = tmp_path / "test.pdf"
    pdf_path.write_bytes(b"%PDF-1.4\nfake-content\n%%EOF")

    with open(pdf_path, "rb") as f:
        response = client.post(
            "/upload",
            files={"file": ("test.pdf", f, "application/pdf")},
        )

    assert response.status_code == 200
    assert response.json()["filename"] == "test.pdf"
    assert response.json()["content_length"] == len(
        "This is extracted text from a valid PDF."
    )
    assert response.json()["extracted_text_preview"] == (
        "This is extracted text from a valid PDF."
    )