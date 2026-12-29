import streamlit as st
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY", "").strip()

if not api_key:
    st.error("GEMINI_API_KEY not found!")
    st.stop()

genai.configure(api_key=api_key)

try:
    model = genai.GenerativeModel("gemini-3.8-flash")
    response = model.generate_content("Say Hello!")
    st.success("Gemini API connected successfully!")
    st.write(response.text)

except Exception as e:
    st.error(f"Gemini API Error: {e}")