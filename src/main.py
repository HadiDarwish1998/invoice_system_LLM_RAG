# import argparse
# import os
# from dotenv import load_dotenv
# from src.extractor import InvoiceExtractor
# from src.extractor_multi_page import InvoiceExtractorMultiPage
# from src.extractor_image import InvoiceExtractorImage
# from src.indexer import InvoiceIndexer
# from src.query_engine import InvoiceQueryEngine


# load_dotenv()

# def main():
    
#     parser = argparse.ArgumentParser(description="Intelligent Invoice Extraction and Retrieval System")
    
    
#     parser.add_argument("--ingest", type=str, help="Path to the PDF file to process and index")
    
    
#     parser.add_argument("--query", type=str, help="The question you want to ask about the invoice")
    
    
#     parser.add_argument("--page", type=int, help="Page number to search within (optional)")

#     args = parser.parse_args()

    
#     extractor = InvoiceExtractor()
#     indexer = InvoiceIndexer()
#     engine = InvoiceQueryEngine(indexer)

    
#     if args.ingest:
#         if not os.path.exists(args.ingest):
#             print(f"[!] Error: The file {args.ingest} does not exist.")
#             return

#         print(f"[*] Processing invoice: {args.ingest}...")
#         extracted_items = extractor.process_invoice(args.ingest)
        
        
#         invoice_id = os.path.basename(args.ingest)
#         if extracted_items and len(extracted_items) > 0:
#             indexer.add_items(extracted_items, invoice_id)
#             print(f"[+] Indexing completed successfully! You can now ask questions.")
#         else:
#             print(f"[!] Warning: No items were extracted from {invoice_id}. Skipping indexing.")

    
#     if args.query:
#         print(f"[*] Searching for: '{args.query}'" + (f" on page {args.page}..." if args.page else "..."))
#         answer = engine.query(args.query, page_number=args.page)
#         print(f"\n[Answer]:\n{answer}\n")

# if __name__ == "__main__":
#     main()


import argparse
import os
from dotenv import load_dotenv

# Importing all available extractors
from src.extractor import InvoiceExtractor
from src.extractor_multi_page import InvoiceExtractorMultiPage
from src.extractor_image import InvoiceExtractorImage
from src.indexer import InvoiceIndexer
from src.query_engine import InvoiceQueryEngine

load_dotenv()

def main():
    parser = argparse.ArgumentParser(description="Intelligent Invoice Extraction and Retrieval System")
    
    # Ingestion arguments
    parser.add_argument("--ingest", type=str, help="Path to the PDF file to process and index")
    parser.add_argument("--mode", type=str, choices=["standard", "multi", "vision"], default="vision",
                        help="Extraction mode: 'standard' (sequential), 'multi' (parallel text), 'vision' (parallel + OCR/Vision)")
    
    # Query arguments
    parser.add_argument("--query", type=str, help="The question you want to ask about the invoice")
    parser.add_argument("--page", type=int, help="Page number to search within (optional)")

    args = parser.parse_args()

    # Initialize Indexer and Engine
    indexer = InvoiceIndexer()
    engine = InvoiceQueryEngine(indexer)

    # 1. Selection of Extractor based on --mode
    if args.mode == "multi":
        print("[*] Using Multi-Page Parallel Text Extractor...")
        extractor = InvoiceExtractorMultiPage()
    elif args.mode == "vision":
        print("[*] Using Vision-Enabled Parallel Extractor (Handles Scans)...")
        extractor = InvoiceExtractorImage()
    else:
        print("[*] Using Standard Sequential Extractor...")
        extractor = InvoiceExtractor()

    # 2. Handle Ingestion
    if args.ingest:
        if not os.path.exists(args.ingest):
            print(f"[!] Error: The file {args.ingest} does not exist.")
            return

        print(f"[*] Processing invoice: {args.ingest}...")
        extracted_items = extractor.process_invoice(args.ingest)
        
        invoice_id = os.path.basename(args.ingest)
        if extracted_items and len(extracted_items) > 0:
            indexer.add_items(extracted_items, invoice_id)
            print(f"[+] Indexing completed successfully! You can now ask questions.")
        else:
            print(f"[!] Warning: No items were extracted from {invoice_id}. Skipping indexing.")

    # 3. Handle Querying
    if args.query:
        print(f"[*] Searching for: '{args.query}'" + (f" on page {args.page}..." if args.page else "..."))
        answer = engine.query(args.query, page_number=args.page)
        print(f"\n[Answer]:\n{answer}\n")

if __name__ == "__main__":
    main()