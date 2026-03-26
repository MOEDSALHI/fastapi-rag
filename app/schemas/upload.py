from pydantic import BaseModel


class UploadResponse(BaseModel):
    filename: str
    content_length: int
    extracted_text_preview: str