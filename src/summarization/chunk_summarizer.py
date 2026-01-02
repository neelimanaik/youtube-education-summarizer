from src.llm.client import call_llm
from src.llm.prompts import CHUNK_SUMMARY_PROMPT

def summarize_chunks(chunks: list[dict]) -> list[dict]:
    summaries = []

    for chunk in chunks:
        print(f"Summarizing chunk {chunk['chunk_id']}/{len(chunks)}...")

        prompt = CHUNK_SUMMARY_PROMPT.format(
            chunk=chunk["text"]
        )

        summary = call_llm(prompt)

        summaries.append({
            "chunk_id": chunk["chunk_id"],
            "start_time": chunk["start_time"],
            "end_time": chunk["end_time"],
            "summary": summary if summary else "SUMMARY_FAILED"
        })

    return summaries