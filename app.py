import streamlit as st
from src.predict import predict_toxicity

st.title("Comment Toxicity Detection")

text = st.text_area("Enter a comment")

if st.button("Predict"):
    if text:
        score = predict_toxicity(text)
        
        if score > 0.5:
            st.error(f"Toxic Comment ❌ (Confidence: {score:.2f})")
        else:
            st.success(f"Non-Toxic Comment ✅ (Confidence: {score:.2f})")
