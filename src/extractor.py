import fitz
from langchain_google_genai import ChatGoogleGenerativeAI
from .models import InvoiceExtraction
import os
from dotenv import load_dotenv
import time

load_dotenv()

class InvoiceExtractor:
    def __init__(self):
        
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0,
            google_api_key=os.getenv("GOOGLE_API_KEY") 
        )
        
        self.structured_llm = self.llm.with_structured_output(InvoiceExtraction)

    def extract_text_from_pdf(self, pdf_path: str):
        doc = fitz.open(pdf_path)
        pages_content = []
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            pages_content.append({
                "text": page.get_text("text"),
                "page_number": page_num + 1
            })
        return pages_content

    def process_invoice(self, pdf_path: str):
        pages = self.extract_text_from_pdf(pdf_path)
        all_extracted_items = []

        for page in pages:
            prompt = f"Extract all line items from this invoice page text: \n\n {page['text']}"
            
            try:
                
                print("start..")
                print(page)
                result = self.structured_llm.invoke(prompt)
                print("Working ....")
                time.sleep(10)
                for item in result.items:
                    item.page_number = page['page_number']
                    all_extracted_items.append(item)
            except Exception as e:
                print(f"Error on page {page['page_number']}: {e}")
        
        return all_extracted_items