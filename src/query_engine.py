from langchain_google_genai import ChatGoogleGenerativeAI
from .indexer import InvoiceIndexer
import os
from dotenv import load_dotenv

load_dotenv()

class InvoiceQueryEngine:
    def __init__(self, indexer: InvoiceIndexer):
        self.indexer = indexer
        
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0,
            google_api_key=os.getenv("GOOGLE_API_KEY")
        )

    def query(self, question: str, page_number: int = None):
        """
        Execute a hybrid query:
        1. Vector Search for semantic questions.
        2. Metadata filtering for structural questions (page number).
        """

        where_filter = None
        if page_number is not None:
            where_filter = {"page_number": page_number}

        question_embedding = self.indexer.embeddings.embed_query(question)

        results = self.indexer.collection.query(
            query_embeddings=[question_embedding], 
            n_results=5,
            where=where_filter
        )

        context = "\n".join(results['documents'][0])
        
        if not context.strip():
            return "Sorry, I couldn't find any matching data for this request in the invoice."

        prompt = f"""
        You are an intelligent invoice assistant.
        Answer the following question STRICTLY using the provided context from the invoice.
        If the information is not in the context, say you don't know. Do not hallucinate.

        Context:
        {context}

        Question: {question}
        
        Answer (in Arabic if the question is in Arabic):
        """

        response = self.llm.invoke(prompt)
        return response.content