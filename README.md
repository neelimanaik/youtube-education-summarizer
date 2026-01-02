# 🎓 Educational YouTube Video Summarization using GenAI

## Overview
Educational platforms like Great Learning produce long-form lecture videos that can overwhelm learners.
Many users want concise, high-quality summaries to decide whether to engage with the full content.

This project implements a **production-grade GenAI summarization pipeline** designed specifically for **educational video transcripts**.

---

## Problem Statement
Manual summarization of educational videos is:
- Time-consuming
- Inconsistent across authors
- Not scalable

The objective is to automate this process using Large Language Models while handling:
- Very long transcripts
- Token limits
- Reliability and auditability requirements

---

## ⚠️ Note on YouTube Integration

This project is designed to summarize educational YouTube videos.
However, the current implementation focuses on the **core summarization pipeline**
and uses **pre-extracted transcripts** as input.

The YouTube ingestion layer (API-based transcript retrieval) is intentionally
kept modular and is planned as an extension. This design reflects
enterprise best practices, where ingestion, processing, and generation
are decoupled for scalability and reliability.

## 🏗️ System Architecture


Transcript Source (YouTube / LMS / File)
→ Cleaning & Preprocessing
→ Semantic Chunking with Timestamps
→ Chunk-level LLM Summarization
→ Hierarchical Aggregation
→ Structured Learning Summary(JSON + Markdown) + Metrics

This hierarchical approach ensures scalability and robustness for long documents.

---

## ✨ Key Features

- Designed for **educational / lecture content**
- Handles long transcripts via chunking
- Timestamp-aware summaries for navigation
- Hierarchical (map-reduce style) summarization
- Fault-tolerant LLM orchestration
- Structured outputs for downstream use
- Lightweight quality metrics for auditability

---

## 📊 Quality Metrics

The system computes lightweight metrics to support quality analysis:

### Compression Ratio
Indicates how much the transcript is condensed.

- Typical range for lectures: **8–15%**
- Observed: ~10%

This shows strong summarization efficiency without over-compression.

---

### Coverage Score
Measures how many important concepts from the transcript appear in the summary.

- Designed for **abstractive summaries**
- Observed: ~0.5

This reflects healthy conceptual retention while allowing paraphrasing.

---

## 📁 Project Structure

youtube-education-summarizer/
├── src/
│ ├── ingestion/
│ ├── preprocessing/
│ ├── llm/
│ ├── summarization/
│ ├── evaluation/
│ └── outputs/
├── data/
├── README.md
├── requirements.txt
└── .gitignore


---

## 🚀 Tech Stack

- Python
- Azure OpenAI
- Prompt Engineering
- Hierarchical Summarization
- Enterprise GenAI Design Patterns

---

## 🔮 Future Enhancements

- Direct YouTube API integration
- Chapter-level summaries
- Topic segmentation
- Human-in-the-loop review
- UI for learners
