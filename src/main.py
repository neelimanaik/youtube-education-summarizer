
import os
import json
from datetime import datetime


from src.ingestion.transcript_loader import load_transcript
from src.preprocessing.cleaner import clean_transcript
from src.preprocessing.chunker import chunk_text, chunk_text_with_timestamps    
from src.summarization.chunk_summarizer import summarize_chunks
from src.summarization.aggregator import aggregate_summaries
from src.evaluation.quality_metrics import compression_ratio, coverage_score

if __name__ == "__main__":
    transcript = load_transcript("data/sample_transcript.txt")
    cleaned = clean_transcript(transcript)
    chunks = chunk_text_with_timestamps(cleaned)

    chunk_summaries = summarize_chunks(chunks)
    final_summary = aggregate_summaries(chunk_summaries)
    
    metrics = {
    "compression_ratio": compression_ratio(transcript, final_summary),
    "coverage_score": coverage_score(transcript, final_summary)
    }
    summary_payload = {
    "type": "educational_video_summary",
    "metrics": metrics,
    "Chunk Summaries": chunk_summaries,
    "Final summary": final_summary
    }
    OUTPUT_DIR = "src/outputs"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    """ output = {
        "generated_at": datetime.now().isoformat(),
        "total_chunks": len(chunks),
        "successful_chunks": sum(
            1 for s in chunk_summaries if s != "SKIPPED_CHUNK"
        ),
        "final_summary": final_summary,
        "chunk_summaries": chunk_summaries
    }
    with open("src/outputs/summary.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
 """
    with open(os.path.join(OUTPUT_DIR, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary_payload, f, indent=2, ensure_ascii=False)

    print("✅ Summary saved to src/outputs/summary.json")
    with open(os.path.join(OUTPUT_DIR, "summary.md"), "w", encoding="utf-8") as f:
        f.write("# 📘 Educational Video Summary\n\n")
        f.write(f"**Generated at:** {datetime.now().isoformat()}\n\n")
        f.write(f"**Metrics:**\n")
        f.write(f"- Compression Ratio: {metrics['compression_ratio']}\n")
        f.write(f"- Coverage Score: {metrics['coverage_score']}\n\n")
        f.write("## 🧩 Chunk Summaries\n\n")
        for cs in chunk_summaries:
            f.write(f"### Chunk {cs['chunk_id']} (Time: {cs['start_time']} min - {cs['end_time']} min)\n")
            f.write(f"{cs['summary']}\n\n")
        f.write("## 📝 Final Summary\n\n")
        f.write(final_summary )

    print("✅ Summary saved to src/outputs/summary.md")

    #print("\n====== FINAL EDUCATIONAL SUMMARY ======\n")
    #print(final_summary)