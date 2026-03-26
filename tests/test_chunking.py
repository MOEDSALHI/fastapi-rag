from app.services.chunking_service import split_text_into_chunks


def test_chunking_basic() -> None:
    text = "A" * 1000

    chunks = split_text_into_chunks(
        text,
        chunk_size=200,
        chunk_overlap=50,
    )

    assert len(chunks) > 0
    assert all(len(chunk) <= 200 for chunk in chunks)


def test_chunking_overlap() -> None:
    text = "ABCDEFGHIJ" * 100

    chunks = split_text_into_chunks(
        text,
        chunk_size=100,
        chunk_overlap=20,
    )

    # vérifier qu'il y a overlap
    assert chunks[0][-20:] == chunks[1][:20]


def test_invalid_overlap() -> None:
    text = "test"

    try:
        split_text_into_chunks(text, chunk_size=100, chunk_overlap=100)
    except ValueError:
        assert True
    else:
        assert False