from src.llm.client import call_llm
from src.llm.prompts import FINAL_SUMMARY_PROMPT

def aggregate_summaries(segment_summaries: list[dict]) -> str | None:
    valid_summaries = [
        #s for s in segment_summaries if s != "SKIPPED_CHUNK"
        cs["summary"] for cs in segment_summaries 
            if cs["summary"] != "SUMMARY_FAILED"
    ]

    if not valid_summaries:
        return None

    combined = "\n\n".join(valid_summaries)
    prompt = FINAL_SUMMARY_PROMPT.format(segment_summaries=combined)

    return call_llm(prompt)
