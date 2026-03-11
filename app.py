import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
from python_agent import generate_prompt
from score import score_prompt
from database import save_prompt, load_prompts

st.set_page_config(page_title="Prompt Engineering Lab", layout="wide")

st.title("AI Prompt Engineering Lab")

menu = st.sidebar.radio(
    "Navigation",
    ["Generate Prompt","Prompt Marketplace"]
)

# -----------------------
# Prompt Generator
# -----------------------

if menu == "Generate Prompt":

    st.header("Generate Optimized Prompt")

    idea = st.text_area("Enter your idea")

    if st.button("Generate Prompt"):

        if idea.strip() == "":
            st.warning("Please enter an idea first")
        else:
            with st.spinner("Generating optimized prompt..."):
                result = generate_prompt(idea)

        score = score_prompt(result)

        st.subheader("Optimized Prompt")
        st.write(result)

        st.metric("Prompt Quality Score", f"{score}/100")

        title = st.text_input("Prompt Title")

        if st.button("Save Prompt"):

            save_prompt(title, result, score)
            st.success("Prompt saved!")

# -----------------------
# Marketplace
# -----------------------

if menu == "Prompt Marketplace":

    st.header("Prompt Marketplace")

    df = load_prompts()

    if len(df) == 0:
        st.info("No prompts yet")
    else:

        for i,row in df.iterrows():

            with st.expander(f"{row['title']}  | Score: {row['score']}"):

                st.write(row["prompt"])