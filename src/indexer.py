import chromadb
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from .models import LineItem
from typing import List
import os
import time  
from dotenv import load_dotenv

load_dotenv()

class InvoiceIndexer:
    def __init__(self, db_path="./chroma_db"):
        self.embeddings = GoogleGenerativeAIEmbeddings(
            model="models/gemini-embedding-001",
            google_api_key=os.getenv("GOOGLE_API_KEY")
        )
        self.client = chromadb.PersistentClient(path=db_path)
        self.collection = self.client.get_or_create_collection(
            name="invoice_line_items"
        )

    def add_items(self, items: List[LineItem], invoice_id: str, batch_size: int = 20):
        """
        تقسيم البيانات إلى دفعات (Batches) لتجنب خطأ 429 RESOURCE_EXHAUSTED
        """
        total_items = len(items)
        print(f"[*] Starting indexing for {total_items} items in batches of {batch_size}...")

        for i in range(0, total_items, batch_size):
            batch_items = items[i : i + batch_size]
            
            ids = []
            documents = []
            metadatas = []

            for idx, item in enumerate(batch_items):
                
                global_idx = i + idx
                unique_id = f"{invoice_id}_p{item.page_number}_{global_idx}"
                
                content = f"Item: {item.description}, Code: {item.item_code}, Total: {item.total_amount}"
                
                metadata = {
                    "invoice_id": invoice_id,
                    "page_number": item.page_number,
                    "item_code": item.item_code or "N/A",
                    "total_amount": float(item.total_amount)
                }

                ids.append(unique_id)
                documents.append(content)
                metadatas.append(metadata)

            
            success = False
            retries = 0
            while not success and retries < 10:
                try:
                    
                    batch_embeddings = self.embeddings.embed_documents(documents)
                    
                    self.collection.add(
                        ids=ids,
                        embeddings=batch_embeddings,
                        documents=documents,
                        metadatas=metadatas
                    )
                    print(f"[+] Indexed batch: {i} to {min(i + batch_size, total_items)}")
                    success = True
                    
                    
                    time.sleep(10) 
                    
                except Exception as e:
                    if "429" in str(e):
                        wait_time = 30 + (retries * 10)
                        print(f"[!] Rate limit hit (429). Waiting {wait_time}s before retry...")
                        time.sleep(wait_time)
                        retries += 1
                    else:
                        print(f"[X] Error indexing batch: {e}")
                        break 

        print(f"[SUCCESS] Finished indexing {total_items} items for invoice {invoice_id}")