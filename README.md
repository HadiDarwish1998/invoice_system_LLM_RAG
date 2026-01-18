# 📑 Intelligent Invoice Extraction & RAG System

An advanced AI-powered system that leverages **Retrieval-Augmented Generation (RAG)** to extract structured line items from invoices (both digital and scanned PDFs) and deliver **accurate, grounded, and context-aware answers** to natural language queries.

The system is designed to handle **large, multi-page invoices (Level 2)** with high reliability, performance, and evaluation rigor.

---

## 🚀 Key Features

* **High-Performance Ingestion** Parallel page processing enables fast extraction even for large, multi-page invoices.
* **Hybrid OCR with Smart Fallback** Automatically detects digital vs. scanned content and switches to **Gemini Vision** when text extraction is insufficient.
* **Rate-Limit Aware & Resilient** Built-in batching and retry logic ensures stable processing under API quota constraints.
* **Smart Retrieval Engine** Combines **semantic vector search** with **metadata filtering** (e.g., page number) for precise and explainable results.
* **Grounded Answer Generation** Strict context grounding ensures answers are derived **only** from retrieved invoice data.
* **Automated Quality Evaluation** Integrated evaluation using **RAGAS metrics**:
    * Faithfulness
    * Relevance
    * Context Recall (to guard against hallucinations)

---

## 📂 Project Structure

```text
invoice_system/
├── README.md              # Project overview and usage guide
├── APPROACH.md            # Design decisions and engineering trade-offs
├── design/
│   └── architecture.md    # System architecture & data flow diagrams
├── src/
│   ├── extractor.py       # Core extraction logic (base & parallel)
│   ├── extractor_image.py # Multimodal Vision / OCR extraction
│   ├── indexer.py         # Vector indexing, batching & rate-limit handling
│   ├── query_engine.py    # RAG retrieval & answer generation
│   ├── models.py          # Pydantic schemas for structured data
│   ├── evaluator.py       # RAGAS-based quality evaluation
│   └── main.py            # CLI entry point
├── data/                  # Sample and test invoices (PDFs), and scrits to create it 
└── requirements.txt       # Python dependencies
```
## 🛠️ Setup & Installation
* **1. Prerequisites**

Python 3.9+ , Google Gemini API Key

* **2. Installation**
Install dependencies using pip:

```Bash
pip install -r requirements.txt
```
* **3. Environment Configuration** 

 .env file in the project root: 
```Bash
GOOGLE_API_KEY="YOUR_API_KEY_HERE"
```
## 💻 Usage (CLI Guide)
* **Phase 1:** ***Ingest & Index an Invoice Process a PDF and store extracted line items in the vector database:***

```Bash
python -m src.main --ingest data/invoice_sample.pdf
```
* **Phase 2:**  ***Semantic Query (Natural Language)
Ask high-level questions across the entire invoice:***

```Bash
python -m src.main --query "What is the total cost for the maintenance services?" 
```
* **Phase 3:** ***Page-Specific Query (Structured Filtering)
Limit retrieval to a specific page for precise answers:***

```Bash
python -m src.main --query "List all items found here" --page 3
```

* **Phase 4:** ***Standard (Sequential) Extraction***
```Bash
python -m src.main --ingest data/invoice_sample.pdf --mode standard
```

* **Phase 5:** ***Parallel Text Extraction***
```Bash
python -m src.main --ingest data/invoice_sample.pdf --mode multi
```

* **Phase 6:** Parallel + OCR / Vision Extraction (Recommended) 
```Bash
python -m src.main --ingest data/invoice_sample.pdf --mode vision
```
### Note: --mode feature is not tested because of limitation of requestes for free API-Token from gemini free trail

## 📊 Quality Assurance & Grounding
***The system is explicitly designed to be Grounded by Construction.***

Using evaluator.py, every generated answer is validated against RAGAS-inspired metrics to ensure it is:

Faithful — strictly derived from invoice data (No Hallucinations).

Relevant — directly answers the user’s question.

Context-Rich — supported by retrieved source items.

This evaluation layer makes the system suitable for high-stakes financial and enterprise use cases.

## 📌 Design Philosophy

* #### Modular Architecture: Clear separation between ingestion, indexing, retrieval, and evaluation.

* #### Local Vector Storage: Optimized for low-latency processing and ease of evaluation.

* #### Scalability-Ready: Parallelism, batching, and retry logic allow smooth scaling to large documents.

For deeper architectural details, see:

design/architecture.md

APPROACH.md

## ✅ Ideal Use Cases
Invoice analysis & auditing

Financial document QA

AI take-home assignments

RAG system demonstrations

Enterprise document intelligence prototypes