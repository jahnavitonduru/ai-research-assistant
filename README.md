# 🧠 GenAI Workspace — Enterprise AI Research & Knowledge Platform

A production-ready multi-document **Hybrid RAG** workspace powered exclusively by **OpenRouter** (OpenAI-compatible API). Upload PDFs, Markdown, TXT, or DOCX documents, chat with streaming verifiable citations, generate summaries, study notes, interactive quizzes, flip-card decks, and interview prep packs — all backed by safe JSON/NumPy/FAISS vector storage and SQLite observability.

---

## ✨ Key Capabilities

| Area | Features |
|---|---|
| **OpenRouter LLM Layer** | Unified OpenRouter integration (`openai` SDK), curated + live `/models` catalog, free-model filter, **automatic retry with exponential backoff**, **fallback model chain**, streaming responses, `/auth/key` live health check, token & latency tracking, and structured error classification. |
| **Multi-Document Ingestion** | PDF (`pypdf` → `pdfplumber` → `pypdfium2` fallback), TXT, MD, DOCX; **SHA-256 deduplication**; upload validation (extension, size, magic-byte signatures, path traversal protection); scanned-PDF detection; JSON-safe metadata sanitization. |
| **Chunking & Embeddings** | Recursive paragraph/sentence-aware chunking with **page-number preservation** for citations; pluggable singleton embedding engine (`sentence-transformers` → `openrouter` → zero-download deterministic 384-d `local-hash`). |
| **Hybrid Retrieval & Vector DB** | Cosine vector similarity (**FAISS `IndexFlatIP`** when installed, else exact NumPy dot product) + pure-Python **Okapi BM25** fused with **Reciprocal Rank Fusion (RRF)**; multi-document filtering; **zero `pickle`** (safe atomic JSON + `.npy` persistence). |
| **Research & Study Suite** | **Streaming Multi-Turn Chat** (persisted in SQLite, strict grounding toggle, inline `[1]` citations), **Summary** (Executive/Detailed/Technical/Bullet/Map-Reduce), **Study Notes** (Outline/Cornell/Cheat Sheet/Exam Revision), **Interactive Quiz** (live scoring + MD/CSV/JSON export), **Interactive Flashcards** (flip deck + mastery tracking + Anki CSV export), **Interview Prep** (role/level/rubric). |
| **Observability & Admin** | Live **Usage Analytics** (tokens, latency, success rate, audit log CSV export), **Embeddings Explorer** (2D SVD PCA map + pairwise cosine comparator), **Vector Store Inspector** (filter, rebuild, export), **Settings** (persisted to SQLite and applied across every page), rotating file logs. |

---

## 🏗 Architecture

```text
app.py                         # Streamlit shell, CSS design system, live status sidebar
config.py                      # Environment-driven configuration & curated model catalogs
services/
  rag_service.py               # Multi-doc ingestion, stratified context, RAG chat, study tools
utils/
  openrouter_llm.py            # OpenRouter client (streaming, retries, fallbacks, /models, /auth/key)
  pdf_reader.py                # Multi-format extractor (PDF, TXT, MD, DOCX)
  chunking.py                  # Recursive boundary- & page-aware chunker
  embeddings.py                # Pluggable singleton embeddings (ST / OpenRouter / local-hash)
  vector_db.py                 # Safe atomic JSON + NumPy / FAISS IndexFlatIP cosine store
  retriever.py                 # Hybrid search (Vector + Okapi BM25 + RRF)
  prompt_builder.py            # Grounded, anti-prompt-injection prompts & JSON schemas
  storage.py                   # SQLite persistence (settings, chats, artifacts, telemetry)
  security.py                  # Path sanitization, magic bytes, metadata cleaning, key masking
  logger.py                    # Rotating file + stream logger
  helper.py                    # Safe upload IO, formatters, Anki/CSV/MD exporters
  ui.py                        # Theme-aware enterprise CSS & shared components
pages/                         # 13 modular Streamlit workspace pages
tests/                         # Pytest unit & integration test suite
```

---

## 🚀 Quick Start (Local)

1. **Create a virtual environment & install dependencies**

   ```bash
   python -m venv .venv
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate

   pip install -r requirements.txt
   ```

   *(Optional for neural local embeddings & FAISS acceleration)*:
   ```bash
   pip install sentence-transformers faiss-cpu
   ```

2. **Configure environment variables**

   ```bash
   cp .env.example .env
   ```
   Set your key from [openrouter.ai/keys](https://openrouter.ai/keys):
   ```env
   OPENROUTER_API_KEY=sk-or-v1-your-key-here
   LLM_MODEL=openrouter/free
   ```

3. **Run the application**

   ```bash
   streamlit run app.py
   ```

4. **Load documents**
   - Go to **Documents** to upload PDF, TXT, MD, or DOCX files.
   - If you already have files in `uploads/`, click **Index uploads/** on the Dashboard or Documents page.

---

## 🧪 Running Tests

```bash
pytest
```

All tests run offline with mocked OpenRouter responses and isolated temporary storage directories.

---

## 🛡 Security Notes

- API keys are never logged or rendered unmasked; `.env` is ignored in `.gitignore`.
- No `pickle` deserialization is used anywhere in the vector store (`allow_pickle=False` for `.npy`, pure JSON metadata).
- Uploaded filenames are sanitized against directory traversal, validated by extension allowlist, size limit, and file magic bytes.
- RAG prompts frame retrieved excerpts as untrusted reference data to mitigate indirect prompt injection.

---

## 🔄 Migration Notes (Gemini → OpenRouter)

- Removed `google-generativeai` from `requirements.txt` and deleted `utils/gemini_llm.py`.
- Replaced all Gemini inference, model selectors, health checks, and docs references with `utils/openrouter_llm.py` using OpenRouter's OpenAI-compatible endpoint (`https://openrouter.ai/api/v1`).
- Unified vector store configuration (eliminated the broken ChromaDB vs FAISS mismatch across `config.py`, `vector_db.py`, `vector_database.py`, and `settings.py`).


# AI Research Assistant

## Overview
AI Research Assistant is an AI-powered application designed to help users explore research topics, retrieve relevant information, and generate useful insights using Artificial Intelligence.

## Features
- AI-powered research assistance
- Information retrieval
- Content summarization
- Question answering
- Research insights generation
- User-friendly interface

## Technologies Used
- Python
- Artificial Intelligence
- Generative AI
- Large Language Models (LLMs)

## Installation

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai-research-assistant
pip install -r requirements.txt
```

## Run Project

```bash
python run.py
```

## Project Goal
To explore Generative AI and develop an intelligent assistant that supports research and information discovery.

## Author
Developed as an AI learning project.
