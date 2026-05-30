import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Page Config
st.set_page_config(
    page_title="AskIt",
    page_icon="📄",
    layout="wide"
)

# Configure Gemini
load_dotenv()
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Load Model
model = genai.GenerativeModel("models/gemini-2.5-flash")

# Sidebar
with st.sidebar:
    st.title("AskIt")
    st.markdown("### Multimodal Document Intelligence")
    st.markdown("---")
    st.markdown("""
    Upload documents and ask intelligent questions.

    Supported:
    - PDFs
    - Images
    - Reports
    - Scanned Docs
    """)

# Main UI
st.title("📄 AskIt")
st.subheader("AI-Powered Document Intelligence System")

uploaded_file = st.file_uploader(
    "Upload a PDF or Image",
    type=["pdf", "png", "jpg", "jpeg"]
)

question = st.text_input(
    "Ask a question about the document"
)

if uploaded_file:
    st.success(f"Uploaded: {uploaded_file.name}")

if uploaded_file and question:

    with st.spinner("Analyzing document..."):

        file_data = uploaded_file.read()

        response = model.generate_content([
            question,
            {
                "mime_type": uploaded_file.type,
                "data": file_data
            }
        ])

        st.markdown("## Answer")
        st.write(response.text)