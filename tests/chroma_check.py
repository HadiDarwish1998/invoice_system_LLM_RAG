import chromadb

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_collection(name="invoice_line_items")

print(collection.peek(limit=10))








