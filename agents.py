from transformers import pipeline

# Load LLM
generator = pipeline("text-generation", model="gpt2")

# -----------------------
# Planner Agent
# -----------------------
def planner_agent(query):
    return f"Break the query into research steps: {query}"

# -----------------------
# Research Agent (RAG)
# -----------------------
def research_agent(query, db):
    docs = db.similarity_search(query, k=3)
    context = " ".join([doc.page_content for doc in docs])
    return context

# -----------------------
# Writer Agent
# -----------------------
def writer_agent(context):
    prompt = f"Summarize and answer clearly:\n{context}"
    result = generator(prompt, max_length=200, num_return_sequences=1)
    return result[0]['generated_text']