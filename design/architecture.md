# System Architecture - Intelligent Invoice RAG

This document details the architectural design of the **Intelligent Invoice Extraction and Retrieval** system. The system is engineered to handle large-scale documents (Level 2) and both digital and scanned PDFs using a **Retrieval-Augmented Generation (RAG)** framework.

---

## 1. High-Level Design Philosophy
The system follows a modular architecture that separates the **Ingestion Pipeline** (Data Extraction & Indexing) from the **Inference Pipeline** (Querying & Generation). This ensures scalability, maintainability, and high performance.

---

## 2. Component Breakdown

### A. Data Extraction Layer (`src/extractor.py`)
This layer is responsible for converting raw PDF files into structured JSON data.

* **Hybrid OCR/Text Strategy:** In `extractor_image.py`, the system detects if a page is an image. It uses programmatic extraction for digital text and triggers **Gemini Vision (Multimodal)** for scanned content.
* **Parallel Execution:** Utilizing `ThreadPoolExecutor` in `extractor_multi_page.py`, the system processes multiple pages concurrently to minimize latency.
* **Schema Enforcement:** Uses **Pydantic models** to guarantee that extracted data strictly follows the required schema (7 mandatory fields).

### B. Indexing & Vector Storage (`src/indexer.py`)
Transforms structured items into searchable vector representations.

* **Semantic Embeddings:** Uses `models/embedding-001` to convert line item descriptions into high-dimensional vectors.
* **Vector Database (ChromaDB):** A high-performance local vector store that manages embeddings and their associated metadata.
* **Metadata Enrichment:** Every vector is tagged with `page_number`, `invoice_id`, and `total_amount`, enabling both semantic search and hard-filtering.

### C. Retrieval & Query Engine (`src/query_engine.py`)
The orchestrator that manages the communication between the user, the database, and the LLM.

* **Hybrid Retrieval:** Combines vector similarity search (for meaning) with metadata filtering (for specific pages).
* **Context Grounding:** Implements a strict **"Grounded" prompt**, ensuring the LLM only answers based on retrieved context to prevent hallucinations.

---

## 3. Data Flow Diagrams

### Ingestion Flow (PDF to DB)
1.  **Input:** PDF file uploaded via CLI.
2.  **Split:** File partitioned into individual pages.
3.  **Extract:** Parallel extraction calls to Gemini API for each page.
4.  **Index:** Results converted to embeddings and stored in ChromaDB.

### Query Flow (Question to Answer)
1.  **Input:** User asks a question (e.g., *"What is the cost of maintenance?"*).
2.  **Retrieve:** System searches ChromaDB for the **Top-K** relevant line items.
3.  **Augment:** Question and retrieved items are packed into a context-rich prompt.
4.  **Generate:** Gemini generates a concise, verified answer.

---


## 4. Engineering Trade-offs

* **Local Storage vs. Cloud:** **ChromaDB** was chosen for zero-latency local operations and ease of setup for take-home evaluations. This avoids the overhead of managing cloud database credentials and network latency during processing.

* **Model Selection:** **gemini-1.5-flash** was selected over 1.5-pro for its superior speed and massive context window. These factors are critical for handling multi-page invoice processing in a cost-effective and time-efficient manner.