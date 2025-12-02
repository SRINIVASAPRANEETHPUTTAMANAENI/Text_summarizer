import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("models/gemini-2.5-flash")

# Streamlit UI
st.title("📝 AI Text Summarizer & Paraphraser (Gemini 2.5 Flash)")

st.write("Enter text below and choose an action.")

text_input = st.text_area("✍️ Input Text", height=250)

action = st.selectbox(
    "Choose Action",
    ["Summarize", "Paraphrase"]
)

if st.button("Generate"):
    if not text_input.strip():
        st.error("Please enter some text.")
    else:
        with st.spinner("Generating response..."):
            if action == "Summarize":
                prompt = f"Summarize the following text clearly:\n\n{text_input}"
            else:
                prompt = f"Paraphrase the following text in a new style:\n\n{text_input}"

            response = model.generate_content(prompt)
            st.subheader("✅ Output")
            st.write(response.text)
