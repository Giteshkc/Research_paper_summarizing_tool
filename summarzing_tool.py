# Import necessary libraries
import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_community.document_loaders import ArxivLoader
import PyPDF2

# Load environment variables (e.g., OpenAI API key)
load_dotenv()

# Streamlit UI Header
st.title("📄 Research Paper Summarizing Tool")

# Choose input method
option = st.radio("Choose input method:", ["Upload PDF", "Search by Title"])

# Paper content variable
paper_input = ""

# Handle PDF Upload
if option == "Upload PDF":
    uploaded_file = st.file_uploader("Upload Research Paper (PDF)", type="pdf")
    if uploaded_file:
        try:
            with st.spinner("Extracting text from PDF..."):
                pdf_reader = PyPDF2.PdfReader(uploaded_file)
                extracted_text = [page.extract_text() or "" for page in pdf_reader.pages]
                paper_input = "\n".join(extracted_text).strip()
            if not paper_input:
                st.error("No text could be extracted from the PDF. Please try another file.")
        except Exception as e:
            st.error(f"Error reading PDF: {e}")

# Handle arXiv search
elif option == "Search by Title":
    paper_title = st.text_input("Enter research paper title (arXiv only):")
    if paper_title:
        try:
            with st.spinner("Searching arXiv..."):
                loader = ArxivLoader(query=paper_title)
                docs = loader.load()
                paper_input = docs[0].page_content if docs else ""
            if not paper_input:
                st.warning("No paper found or failed to load from arXiv.")
        except Exception as e:
            st.error(f"Error fetching from arXiv: {e}")

# Style and length selection
style_input = st.selectbox("Select explanation style", [
    "Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"
])

length_input = st.selectbox("Select explanation length", [
    "Short (1-2 paragraphs)", "Medium (2-3 paragraphs)", "Large (detailed explanation)"
])

# Prompt template
template = PromptTemplate(
    input_variables=["paper_input", "style_input", "length_input"],
    template=(
        "Explain the following research paper content:\n\n{paper_input}\n\n"
        "in a {style_input} style and {length_input} length. "
        "If possible, provide references in APA 7th edition format."
    )
)

# Load OpenAI model
model = ChatOpenAI(model="gpt-4")

# Summarize button with unique key
if st.button("Summarize", key="summarize_button"):
    if not paper_input:
        st.warning("Please upload a PDF or enter a valid paper title.")
    else:
        with st.status("Generating summary...", expanded=True):
            try:
                prompt = template.invoke({
                    "paper_input": paper_input,
                    "style_input": style_input,
                    "length_input": length_input
                })
                result = model.invoke(prompt)
                summary = result.content.strip()
                if summary:
                    st.subheader("📌 Summary:")
                    st.markdown(summary)
                else:
                    st.warning("No summary was returned. Please try again.")
            except Exception as e:
                st.error(f"An error occurred while summarizing: {e}")
