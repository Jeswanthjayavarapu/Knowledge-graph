import streamlit as st
from src.ocr import extract_text_from_image
from src.extractor import extract_entities
from src.graph_builder import save_document_graph
from src.qa import answer_question

st.set_page_config(
    page_title="Visual Knowledge Graph RAG Assistant",
    layout="wide"
)

st.title("Visual Knowledge Graph RAG Assistant")
st.write(
    "Upload an invoice, receipt, or document image to extract text, entities, save a knowledge graph, and ask questions from the latest uploaded image."
)

if "latest_document_id" not in st.session_state:
    st.session_state["latest_document_id"] = None

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file:
    st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)

    with st.spinner("Extracting text using OCR..."):
        extracted_text = extract_text_from_image(uploaded_file)

    st.subheader("Extracted OCR Text")
    st.text_area("OCR Output", extracted_text, height=300)

    if extracted_text.strip():
        with st.spinner("Extracting entities and relationships..."):
            extracted_data = extract_entities(extracted_text)

        st.subheader("Extracted Entities & Relationships")
        st.json(extracted_data)

        with st.spinner("Saving graph to Neo4j..."):
            document_id = save_document_graph(extracted_text, extracted_data)
            st.session_state["latest_document_id"] = document_id

        st.success(f"Graph saved to Neo4j successfully. Document ID: {document_id}")

    else:
        st.warning("No text detected. Try a clearer invoice or receipt image.")

st.divider()
st.subheader("Ask Questions from Latest Uploaded Image Graph")

question = st.text_input("Ask a question about the latest uploaded document/image")

if st.button("Ask"):
    if not st.session_state["latest_document_id"]:
        st.warning("Please upload an image first.")
    elif question.strip():
        with st.spinner("Retrieving latest graph context and generating answer..."):
            answer = answer_question(
                question,
                st.session_state["latest_document_id"]
            )

        st.subheader("Answer")
        st.write(answer)
    else:
        st.warning("Please enter a question.")
