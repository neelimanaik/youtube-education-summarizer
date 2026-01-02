CHUNK_SUMMARY_PROMPT = """
You are an expert educator summarizing a lecture transcript.
Given the following chunk of text, 
1. provide a concise summary that captures the main points and key information.
2. Ensure the summary is clear and easy to understand.
3. Identify main themes or topics discussed in the chunk.
4. Highlight any important details or insights.
5. If any examples are provided in the text, include them in the summary.
6. Do not include any personal opinions or external information; focus solely on the content provided.
7. tone should be factual and educational.

Transcript Segment:
{chunk}
"""

FINAL_SUMMARY_PROMPT = """
You are an expert at synthesizing information from multiple summaries. 
Given the following summaries of text chunks,
1. Create an executive summary (5–7 bullet points)
2. List key concepts with short explanations
3. Provide 5 concise learning takeaways

Segment Summaries:
{segment_summaries}
"""
