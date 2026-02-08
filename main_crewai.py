# app.py
import streamlit as st
from dotenv import load_dotenv
from crew_ai import crew_system

load_dotenv()

st.set_page_config(page_title="Web Search-Agent", page_icon="🤖", layout="centered")

st.title("🤖 Web Search-Agent")
st.caption("Ask a question and get the agent's final answer.")

question = st.text_input("Enter your question", placeholder="e.g., What is Machine Learning?")

col1, col2 = st.columns([1, 1])
with col1:
    run = st.button("Run", type="primary", use_container_width=True)
with col2:
    clear = st.button("Clear", use_container_width=True)

if clear:
    st.session_state.pop("answer", None)
    st.rerun()

if run:
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Thinking..."):
            try:
                result = crew_system.kickoff(inputs={"topic": question.strip()})

                # Prefer .raw (CrewOutput), but fall back safely
                answer = getattr(result, "raw", None) or getattr(result, "output", None) or str(result)

                st.session_state["answer"] = answer

            except Exception as e:
                st.error(f"Something went wrong:\n\n{e}")

if "answer" in st.session_state:
    st.subheader("✅ Final Output")
    st.write(st.session_state["answer"])
