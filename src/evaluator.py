from langchain_google_genai import ChatGoogleGenerativeAI
import os

class RAGEvaluator:
    def __init__(self):
        self.judge_llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0,
            google_api_key=os.getenv("GOOGLE_API_KEY")
        )

    def evaluate_response(self, question, context, answer):
        """
        Evalute the answer depends on RAGAS
        """
        prompt = f"""
        You are an AI Quality Auditor. Evaluate the RAG system's performance based on:
        
        Question: {question}
        Context (Extracted Invoice Data): {context}
        Generated Answer: {answer}

        Provide a score from 0.0 to 1.0 for the following metrics with a brief reason:
        1. Faithfulness: Is the answer derived ONLY from the context?
        2. Answer Relevance: Does the answer address the question?
        3. Context Recall: Does the context contain the necessary info to answer?

        Output Format (JSON):
        {{
            "faithfulness": float,
            "relevance": float,
            "context_recall": float,
            "reasoning": str
        }}
        """
        
        response = self.judge_llm.invoke(prompt)
        return response.content


