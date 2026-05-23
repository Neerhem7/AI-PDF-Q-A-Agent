import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(page_title="AI PDF Q&A Agent")

st.title("AI PDF Q&A Agent")

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file:
    files = {
        "file": (
            uploaded_file.name,
            uploaded_file.getvalue(),
            "application/pdf"
        )
    }

    with st.spinner("Processing PDF..."):
        response = requests.post(
            f"{API_URL}/pdf/upload-pdf",
            files=files
        )

    st.success("PDF uploaded successfully")

question = st.text_input("Ask a question")

if st.button("Get Answer"):
    with st.spinner("Generating answer..."):
        response = requests.post(
            f"{API_URL}/pdf/ask",
            params={"question": question}
        )

        data = response.json()

    # st.write(data)
    if "answer" in data:
        st.subheader("Answer")
        st.write(data["answer"])

        st.subheader("Latency")
        st.write(f'{data["latency_seconds"]} seconds')

    else:
        st.error("No answer returned from API")
