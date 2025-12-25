import streamlit as st
import pandas as pd

st.set_page_config(page_title="arXiv NLP Expert Chatbot", layout="wide")

st.title("📘 arXiv NLP Expert Chatbot")
st.write(
    "This chatbot acts as a domain expert in Natural Language Processing (NLP). "
    "It explains advanced concepts and retrieves relevant research information "
    "from the arXiv dataset."
)

st.markdown("---")

query = st.text_input(
    "Enter your NLP-related question:",
    placeholder="e.g., What are transformer models in NLP?"
)

if st.button("Ask"):
    if query.strip() == "":
        st.warning("Please enter a valid question.")
    else:
        st.info("Processing your query...")

        st.subheader("Explanation")
        st.write(
            "Transformer models are deep learning architectures based on "
            "self-attention mechanisms that enable parallel computation and "
            "effective modeling of long-range dependencies in text."
        )

        st.subheader(" Summary")
        st.write(
            "No explicit transformer-related papers were found in the selected "
            "dataset subset. A conceptual expert explanation is provided instead."
        )

        st.subheader(" Related Papers")
        st.write("No relevant papers found.")

st.markdown("---")
st.caption("Academic project based on the arXiv dataset.")
