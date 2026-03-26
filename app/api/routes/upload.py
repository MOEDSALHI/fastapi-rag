# import os
# import tempfile

# from fastapi import APIRouter, UploadFile, File, HTTPException

# from app.schemas.upload import UploadResponse
# from app.services.pdf_service import extract_text_from_pdf

# router = APIRouter(tags=["upload"])


# @router.post("/upload", response_model=UploadResponse)
# async def upload_pdf(file: UploadFile = File(...)) -> UploadResponse:
#     # 1. Validation type fichier
#     if file.content_type != "application/pdf":
#         raise HTTPException(status_code=400, detail="File must be a PDF")

#     # 2. Sauvegarde temporaire
#     try:
#         with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
#             content = await file.read()
#             tmp.write(content)
#             tmp_path = tmp.name

#         # 3. Extraction texte
#         extracted_text = extract_text_from_pdf(tmp_path)

#         if not extracted_text.strip():
#             raise HTTPException(
#                 status_code=400,
#                 detail="No extractable text found (maybe scanned PDF)"
#             )

#         return UploadResponse(
#             filename=file.filename,
#             content_length=len(extracted_text),
#             extracted_text_preview=extracted_text[:500]
#         )

#     finally:
#         if os.path.exists(tmp_path):
#             os.remove(tmp_path)

import os
import tempfile

from fastapi import APIRouter, File, HTTPException, UploadFile

from app.schemas.upload import UploadResponse
from app.services.pdf_service import PDFExtractionError, extract_text_from_pdf

router = APIRouter(tags=["upload"])


@router.post("/upload", response_model=UploadResponse)
async def upload_pdf(file: UploadFile = File(...)) -> UploadResponse:
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="File must be a PDF")

    tmp_path: str | None = None

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name

        extracted_text = extract_text_from_pdf(tmp_path)
        # from app.services.chunking_service import split_text_into_chunks

        # extracted_text = extract_text_from_pdf(tmp_path)

        # chunks = split_text_into_chunks(extracted_text)

        # print(f"Number of chunks: {len(chunks)}")

        return UploadResponse(
            filename=file.filename or "unknown.pdf",
            content_length=len(extracted_text),
            extracted_text_preview=extracted_text[:500],
        )

    except PDFExtractionError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    finally:
        if tmp_path and os.path.exists(tmp_path):
            os.remove(tmp_path)