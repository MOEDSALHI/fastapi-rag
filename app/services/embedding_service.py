from openai import OpenAI

from app.core.config import get_settings


class EmbeddingService:
    def __init__(self) -> None:
        settings = get_settings()
        self.model = settings.openai_embedding_model
        self.client = OpenAI(
            api_key=settings.openai_api_key,
            timeout=settings.openai_timeout,
        )

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        cleaned_texts = [text.strip() for text in texts if text and text.strip()]

        if not cleaned_texts:
            raise ValueError("texts must contain at least one non-empty string")

        response = self.client.embeddings.create(
            model=self.model,
            input=cleaned_texts,
        )

        return [item.embedding for item in response.data]

# from openai import OpenAI

# from app.core.config import get_settings


# class EmbeddingService:
#     def __init__(self, client: OpenAI | None = None) -> None:
#         settings = get_settings()
#         self.model = settings.openai_embedding_model
#         self.client = client or OpenAI(
#             api_key=settings.openai_api_key,
#             timeout=settings.openai_timeout,
#         )

#     def embed_texts(self, texts: list[str]) -> list[list[float]]:
#         cleaned_texts = [text.strip() for text in texts if text and text.strip()]

#         if not cleaned_texts:
#             raise ValueError("texts must contain at least one non-empty string")

#         response = self.client.embeddings.create(
#             model=self.model,
#             input=cleaned_texts,
#         )

#         return [item.embedding for item in response.data]