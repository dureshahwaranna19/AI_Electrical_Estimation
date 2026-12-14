import os
import streamlit as st
from dotenv import load_dotenv
from modules.ingest import ingest_files
from modules.retrieval import retrieve
from modules.answer import generate_answer

load_dotenv()
st.set_page_config(page_title="Electrical Estimator — RAG Starter", layout="wide")
st.title("Electrical Estimator — Document RAG")
st.caption("Starter MVP: upload electrical specifications and drawings, index their text, and ask grounded questions.")

with st.sidebar:
    st.header("Knowledge base")
    project = st.text_input("Project name", value="demo-project")
    uploaded = st.file_uploader(
        "Upload documents",
        type=["pdf", "txt", "docx"],
        accept_multiple_files=True,
        help="PDF text extraction works best with text-based PDFs. Scanned drawings need OCR, added in a later milestone."
    )
    if st.button("Index uploaded documents", type="primary", disabled=not uploaded):
        with st.spinner("Extracting, tokenizing, chunking and embedding..."):
            try:
                result = ingest_files(uploaded, project)
                st.success(f"Indexed {result['chunks']} chunks from {result['files']} file(s).")
            except Exception as exc:
                st.error(f"Indexing failed: {exc}")

st.subheader("Ask your project documents")
question = st.text_area(
    "Question",
    placeholder="Example: What cable size is specified for the lighting circuits?",
    height=90
)
top_k = st.slider("Retrieved passages", min_value=2, max_value=8, value=4)
if st.button("Ask", disabled=not question.strip()):
    with st.spinner("Searching your project knowledge base..."):
        try:
            passages = retrieve(question, project, top_k=top_k)
            if not passages:
                st.warning("No relevant passages found. Upload and index documents first.")
            else:
                answer = generate_answer(question, passages)
                st.markdown("### Answer")
                st.write(answer)
                st.markdown("### Retrieved source passages")
                for i, item in enumerate(passages, 1):
                    with st.expander(f"{i}. {item['source']} — page {item.get('page', 'N/A')} (similarity distance: {item['distance']:.3f})"):
                        st.write(item["text"])
        except Exception as exc:
            st.error(f"Query failed: {exc}")

st.divider()
st.caption("Important: Treat outputs as draft assistance. Verify quantities, ratings, code compliance and design decisions with a qualified electrical professional.")
