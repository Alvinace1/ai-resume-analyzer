import streamlit as st
from openai import OpenAI

from dotenv import load_dotenv
load_dotenv()

# Initialize OpenAI client
import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.title("🤖 AI Resume Analyzer")

st.write("Paste your resume below and get AI feedback.")

resume_text = st.text_area("Your Resume", height=300)

if st.button("Analyze Resume"):
    if resume_text.strip() == "":
        st.warning("Please paste your resume first.")
    else:
        with st.spinner("Analyzing..."):
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a professional recruiter. Analyze resumes and give constructive feedback."
                    },
                    {
                        "role": "user",
                        "content": f"Review this resume and suggest improvements:\n\n{resume_text}"
                    }
                ]
            )

            feedback = response.choices[0].message.content
            st.subheader("📊 Feedback")
            st.write(feedback)