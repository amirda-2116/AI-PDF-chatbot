import streamlit as st
import tempfile

# import your AI logic
from main import build_vector_db_from_pdf, get_answer_from_notes

st.title("📘 Notes-based AI Chatbot")

# ---------- PDF UPLOAD ----------
uploaded_file = st.file_uploader(
    "Upload your notes (PDF)",
    type=["pdf"]
)

# stop if no PDF
if uploaded_file is None:
    st.info("Please upload a PDF to start.")
    st.stop()

# ---------- PROCESS PDF ONLY ONCE ----------
if "index" not in st.session_state:
    with st.spinner("Processing PDF..."):
        # save uploaded pdf temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.read())
            pdf_path = tmp.name

        index, chunks = build_vector_db_from_pdf(pdf_path)

        st.session_state.index = index
        st.session_state.chunks = chunks

    st.success("PDF processed successfully!")

# ---------- CHAT HISTORY ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

# show previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# ---------- USER QUESTION ----------
question = st.chat_input("Ask a question from your notes...")

if question:
    # show user question
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )
    with st.chat_message("user"):
        st.write(question)

    # get answer from AI
    answer = get_answer_from_notes(
        question,
        st.session_state.index,
        st.session_state.chunks
    )

    # show assistant reply
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
    with st.chat_message("assistant"):
        st.write(answer)
