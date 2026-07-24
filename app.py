import streamlit as st
from transformers import pipeline
generator = pipeline(
    "text-generation",
    model="gpt2"
)
st.title("AI Quote Generator")

topic = st.text_input(
    "Topic"
)
if st.button("Generate"):
    result = generator(
        f"Quote about {topic}",
        max_new_tokens=40
    )
    st.write(
        result[0]["generated_text"]
    )
