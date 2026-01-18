import fitz
from langchain_google_genai import ChatGoogleGenerativeAI
from .models import InvoiceExtraction
import os
import time
import random
import concurrent.futures 
from dotenv import load_dotenv

load_dotenv()

class InvoiceExtractorMultiPage:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0,
            google_api_key=os.getenv("GOOGLE_API_KEY")
        )
        self.structured_llm = self.llm.with_structured_output(InvoiceExtraction)

    def process_single_page(self, page_data):
        prompt = f"Extract all line items from this invoice page text: \n\n {page_data['text']}"
        retries = 0
        while retries < 5:
            try:
                time.sleep(random.uniform(2, 4)) 
                result = self.structured_llm.invoke(prompt)
                for item in result.items:
                    item.page_number = page_data['page_number']
                return result.items
            except Exception as e:
                if "429" in str(e):
                    retries += 1
                    wait = (20 * retries) + random.uniform(1, 5)
                    print(f"[!] Page {page_data['page_number']} hit 429. Sleeping {wait:.1f}s...")
                    time.sleep(wait)
                else:
                    print(f"Error on page {page_data['page_number']}: {e}")
                    return []
        return []

    def process_invoice(self, pdf_path: str):
        pages = self.extract_text_from_pdf(pdf_path)
        all_extracted_items = []

        
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
            future_to_page = {executor.submit(self.process_single_page, page): page for page in pages}
            for future in concurrent.futures.as_completed(future_to_page):
                page_items = future.result()
                all_extracted_items.extend(page_items)
        
        return all_extracted_items

    def extract_text_from_pdf(self, pdf_path: str):
        doc = fitz.open(pdf_path)
        pages_content = []
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            pages_content.append({"text": page.get_text("text"), "page_number": page_num + 1})
        return pages_content