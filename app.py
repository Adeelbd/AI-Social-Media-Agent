import streamlit as st
from ai_model import generate_post
from socialmedia import post_to_discord
from utils import save_post, is_duplicate
import asyncio

st.title("AI Social Media Agent")

topic = st.text_input("Enter topic")
style = st.selectbox("Select style", ["Funny", "Professional", "Motivational"])

if st.button("Generate & Post"):
    if topic:
        prompt = f"Write a {style} social media post about {topic}"
        post = generate_post(prompt)

        if not is_duplicate(post):
            save_post(post)

            # Post to Discord
            asyncio.run(post_to_discord("AI Generated Post", post))

            st.subheader("Generated Post:")
            st.write(post)
            st.success("Posted successfully!")
        else:
            st.warning("Duplicate post detected!")
    else:
        st.warning("Enter a topic")