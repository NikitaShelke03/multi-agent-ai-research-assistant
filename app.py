import streamlit as st
from rag import load_vector_db
from agents import planner_agent, research_agent, writer_agent
from langgraph.graph import StateGraph

# Load DB
db = load_vector_db()

# -----------------------
# Workflow Function
# -----------------------
def agent_workflow(state):
    query = state["query"]

    plan = planner_agent(query)
    context = research_agent(query, db)
    answer = writer_agent(context)

    return {
        "plan": plan,
        "context": context,
        "response": answer
    }

# -----------------------
# LangGraph Setup
# -----------------------
graph = StateGraph(dict)
graph.add_node("workflow", agent_workflow)
graph.set_entry_point("workflow")
app_graph = graph.compile()

# -----------------------
# Streamlit UI
# -----------------------
st.set_page_config(page_title="Multi-Agent AI Assistant", layout="wide")

st.title("🤖 Multi-Agent AI Research Assistant")

query = st.text_input("🔍 Enter your query:")

if query:
    result = app_graph.invoke({"query": query})

    st.subheader("🧠 Planner Output")
    st.write(result["plan"])

    st.subheader("📚 Retrieved Context")
    st.write(result["context"])

    st.subheader("✍️ Final Answer")
    st.write(result["response"])