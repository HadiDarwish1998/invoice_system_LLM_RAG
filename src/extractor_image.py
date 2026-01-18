import fitz  
import io
import os
import time
import random
import base64
import concurrent.futures
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage 
from .models import InvoiceExtraction

load_dotenv()

class InvoiceExtractorImage:
    def __init__(self):
        
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash", 
            temperature=0,
            google_api_key=os.getenv("GOOGLE_API_KEY")
        )
        self.structured_llm = self.llm.with_structured_output(InvoiceExtraction)

    def process_single_page(self, page_index, pdf_path):
        """Processes a page whether it is text or an image with rate-limit protection."""
        doc = fitz.open(pdf_path)
        page = doc.load_page(page_index)
        text = page.get_text("text").strip()
        
        retries = 0
        max_retries = 5

        while retries < max_retries:
            try:
                time.sleep(random.uniform(3, 6)) 
                if len(text) > 20: 
                    prompt = f"Extract all line items from this invoice text (Page {page_index+1}):\n{text}"
                    result = self.structured_llm.invoke(prompt)
                else:                    
                    print(f"[*] Page {page_index+1} looks like an image. Using Vision API...")
                    pix = page.get_pixmap(matrix=fitz.Matrix(2, 2)) 
                    img_data = pix.tobytes("png")
                    
                    message = HumanMessage(
                        content=[
                            {"type": "text", "text": "Extract all line items from this invoice image in JSON format."},
                            {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{self._bytes_to_base64(img_data)}"}}
                        ]
                    )
                    result = self.structured_llm.invoke([message])

                
                for item in result.items:
                    item.page_number = page_index + 1
                return result.items

            except Exception as e:
                if "429" in str(e):
                    retries += 1
                    wait_time = (30 * retries) + random.uniform(2, 10)
                    print(f"[!] Rate limit (429) on Page {page_index+1}. Retrying in {wait_time:.1f}s...")
                    time.sleep(wait_time)
                else:
                    print(f"[X] Non-retryable error on Page {page_index+1}: {e}")
                    return []
        
        print(f"[!] Failed to process Page {page_index+1} after {max_retries} attempts.")
        return []

    def _bytes_to_base64(self, binary_data):
        return base64.b64encode(binary_data).decode('utf-8')

    def process_invoice(self, pdf_path: str):
        doc = fitz.open(pdf_path)
        num_pages = len(doc)
        all_extracted_items = []

        print(f"[*] Processing {num_pages} pages using Vision-capable extractor...")

        
        
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
            futures = [executor.submit(self.process_single_page, i, pdf_path) for i in range(num_pages)]
            for future in concurrent.futures.as_completed(futures):
                items = future.result()
                if items:
                    all_extracted_items.extend(items)
        
        
        all_extracted_items.sort(key=lambda x: x.page_number)
        return all_extracted_items