import os
from openai import OpenAI
from rag.vector_store import store

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", "mock-key-for-now"))

def generate_rag_response(query: str, ticker: str = None) -> tuple:
    """
    Search vector base for context and call OpenAI to generate an explanation.
    """
    if ticker:
        search_query = f"{ticker} {query}"
    else:
        search_query = query
        
    results = store.search(search_query, top_k=5)
    
    context_str = "\n".join([f"- {res.get('title')} (score: {res.get('score', 0)})" for res in results])
    
    if not context_str:
        context_str = "No recent news found for the context."

    prompt = f"""You are a professional AI stock trading assistant.
A user asked: "{query}"

Here is the most relevant recent news context retrieved from our database regarding this stock:
{context_str}

Provide a concise, analytical response (max 3 sentences) explaining the current market posture. 
If the user asks "Why should I buy X", synthesize the news. Be professional, direct, and sound like a financial advisor.
"""
    
    # Check if OPENAI API key is real, else return a fallback to avoid crash
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "your-openai-api-key-here" or api_key == "mock-key-for-now":
        # Fallback behaviour if they didn't really provide a key yet
        return f"[MOCK] Based on the context: {context_str[:100]}..., {ticker} is showing interesting activity. Please add a valid OPENAI_API_KEY to see real AI generation.", results

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a pragmatic, data-driven financial trading AI."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=150
        )
        answer = response.choices[0].message.content.strip()
    except Exception as e:
        answer = f"Error generating insight: {str(e)}"
        
    return answer, results
