from typing import List


def split_text_into_chunks(
    text: str,
    chunk_size: int = 500,
    chunk_overlap: int = 100,
) -> List[str]:
    """
    Split text into overlapping chunks.

    Args:
        text: raw text
        chunk_size: max size of each chunk
        chunk_overlap: overlap between chunks

    Returns:
        list of text chunks
    """

    if chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be smaller than chunk_size")

    chunks: List[str] = []

    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end]

        chunks.append(chunk.strip())

        start += chunk_size - chunk_overlap

    return chunks