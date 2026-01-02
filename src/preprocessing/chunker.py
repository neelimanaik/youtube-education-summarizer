
def chunk_text_with_timestamps(
    text: str,
    chunk_size: int = 500,
    overlap: int = 50,
    words_per_minute: int = 150
):
    words = text.split()
    chunks = []

    start = 0
    chunk_index = 0

    while start < len(words):
        end = start + chunk_size
        chunk_words = words[start:end]

        # estimate timestamps
        start_min = int((start / words_per_minute))
        end_min = int((end / words_per_minute))

        chunks.append({
            "chunk_id": chunk_index,
            "text": " ".join(chunk_words),
            "start_time": round(start_min, 2),
            "end_time": round(end_min, 2)
        })

        start += chunk_size - overlap
        chunk_index += 1

    return chunks


def chunk_text(text: str, chunk_size: int= 500, overlap: int = 50) -> list:
    """
    Splits the input text into chunks of specified size.

    Parameters:
    text (str): The input text to be chunked.
    chunk_size (int): The size of each chunk.
    overlap (int): The number of overlapping characters between chunks.

    Returns:
    list: A list of text chunks.
    """
    chunks = []
    start = 0
    words = text.split()
    

    while start < len(words):
        end = start + chunk_size
        chunk = ' '.join(words[start:end])  
        chunks.append(chunk)
        start += chunk_size - overlap  # Move the start index forward with overlap

    return chunks