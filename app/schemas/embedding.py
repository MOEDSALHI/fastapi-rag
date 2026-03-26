from pydantic import BaseModel


class EmbeddingResult(BaseModel):
    text: str
    vector: list[float]