# from pypdf import PdfReader


# def extract_text_from_pdf(file_path: str) -> str:
#     reader = PdfReader(file_path)

#     text_chunks: list[str] = []

#     for page in reader.pages:
#         text = page.extract_text()
#         if text:
#             text_chunks.append(text)

#     return "\n".join(text_chunks)


from pypdf import PdfReader
from pypdf.errors import PdfReadError, PdfStreamError


class PDFExtractionError(Exception):
    """Raised when a PDF cannot be read or text cannot be extracted."""


def extract_text_from_pdf(file_path: str) -> str:
    try:
        reader = PdfReader(file_path)
    except (PdfReadError, PdfStreamError, Exception) as exc:
        raise PDFExtractionError("Invalid or corrupted PDF file") from exc

    text_chunks: list[str] = []

    for page in reader.pages:
        text = page.extract_text()
        if text:
            text_chunks.append(text)

    extracted_text = "\n".join(text_chunks).strip()

    if not extracted_text:
        raise PDFExtractionError(
            "No extractable text found in PDF (possibly scanned or empty)"
        )

    return extracted_text