from types import SimpleNamespace

import pytest

from app.services.embedding_service import EmbeddingService


class FakeEmbeddingsAPI:
    def create(self, model: str, input: list[str]):
        return SimpleNamespace(
            data=[
                SimpleNamespace(embedding=[0.1, 0.2, 0.3]),
                SimpleNamespace(embedding=[0.4, 0.5, 0.6]),
            ]
        )


class FakeOpenAIClient:
    def __init__(self) -> None:
        self.embeddings = FakeEmbeddingsAPI()


def test_embed_texts_returns_vectors(monkeypatch) -> None:
    def fake_init(self) -> None:
        self.model = "fake-embedding-model"
        self.client = FakeOpenAIClient()

    monkeypatch.setattr(EmbeddingService, "__init__", fake_init)

    service = EmbeddingService()
    vectors = service.embed_texts(["chunk 1", "chunk 2"])

    assert len(vectors) == 2
    assert vectors[0] == [0.1, 0.2, 0.3]
    assert vectors[1] == [0.4, 0.5, 0.6]


def test_embed_texts_rejects_empty_input(monkeypatch) -> None:
    def fake_init(self) -> None:
        self.model = "fake-embedding-model"
        self.client = FakeOpenAIClient()

    monkeypatch.setattr(EmbeddingService, "__init__", fake_init)

    service = EmbeddingService()

    with pytest.raises(ValueError, match="at least one non-empty string"):
        service.embed_texts(["", "   "])