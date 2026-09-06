# ==========================================
# GenAI Cold Email Generator (FINAL VERSION)
# Secure + Humanizer Enabled
# ==========================================

import os
import json
import requests
import pandas as pd
import streamlit as st
from bs4 import BeautifulSoup

from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
import chromadb

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="GenAI Cold Email Generator", layout="wide")

st.title("GenAI Cold Email Generator")
st.caption("AI-powered job email generator with human-like tone")

# -------------------------------
# LOAD API KEY (SECURE)
# -------------------------------
try:
    os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
except:
    st.error("API key missing. Add it in .streamlit/secrets.toml")
    st.stop()

# -------------------------------
# SIDEBAR
# -------------------------------
st.sidebar.header("Portfolio Upload")
portfolio_file = st.sidebar.file_uploader("Upload Portfolio CSV", type=["csv"])

use_humanizer = st.sidebar.checkbox("Enable Human-like Email", value=True)

st.sidebar.markdown("CSV format: skill, link")

# -------------------------------
# INPUT
# -------------------------------
job_url = st.text_input("Paste Job URL (optional)")

manual_jd = st.text_area(
    "OR paste job description manually",
    height=200
)

# -------------------------------
# FUNCTION: SCRAPE JOB
# -------------------------------
def load_job_description(url):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")
        return soup.get_text(separator=" ")
    except:
        return ""

# -------------------------------
# BUTTON ACTION
# -------------------------------
if st.button("Generate Cold Email"):

    if not portfolio_file:
        st.error("Upload portfolio CSV")
        st.stop()

    if not manual_jd.strip() and not job_url.strip():
        st.error("Provide job description")
        st.stop()

    with st.spinner("Generating..."):

        llm = ChatGroq(
            model_name="openai/gpt-oss-120b",
            temperature=0.3
        )

        # -------------------------------
        # GET JOB TEXT
        # -------------------------------
        page_data = manual_jd if manual_jd.strip() else load_job_description(job_url)

        if not page_data:
            st.error("Could not fetch job description")
            st.stop()

        # -------------------------------
        # EXTRACT JOB INFO
        # -------------------------------
        extract_prompt = PromptTemplate(
            template="""
            Extract job details.

            Return ONLY JSON:
            {{
              "role": "",
              "company": "",
              "experience": "",
              "skills": []
            }}

            Text:
            {page_data}
            """,
            input_variables=["page_data"]
        )

        response = llm.invoke(extract_prompt.format(page_data=page_data))
        raw = response.content.strip()

        # SAFE JSON PARSE
        try:
            start = raw.find("{")
            end = raw.rfind("}") + 1
            job = json.loads(raw[start:end])
        except:
            st.error("Failed to extract job info")
            st.stop()

        # -------------------------------
        # LOAD PORTFOLIO
        # -------------------------------
        df = pd.read_csv(portfolio_file)

        client = chromadb.Client()
        collection = client.get_or_create_collection("portfolio")

        for i, row in df.iterrows():
            collection.add(
                documents=[str(row["skill"])],
                metadatas=[{"link": str(row["link"])}],
                ids=[str(i)]
            )

        # -------------------------------
        # MATCH SKILLS
        # -------------------------------
        skills = job.get("skills", [])

        if not skills:
            st.error("No skills extracted")
            st.stop()

        results = collection.query(
            query_texts=[", ".join(skills)],
            n_results=2
        )

        links = [meta["link"] for meta in results["metadatas"][0]]

        # -------------------------------
        # EMAIL GENERATION
        # -------------------------------
        email_prompt = PromptTemplate(
            template="""
            Write a short professional cold email.

            Role: {role}
            Company: {company}
            Skills: {skills}
            Portfolio: {links}

            Keep it concise and include CTA.
            """,
            input_variables=["role", "company", "skills", "links"]
        )

        email = llm.invoke(
            email_prompt.format(
                role=job.get("role", ""),
                company=job.get("company", ""),
                skills=", ".join(skills),
                links=", ".join(links)
            )
        )

        final_email = email.content

        # -------------------------------
        # HUMANIZER
        # -------------------------------
        if use_humanizer:
            humanizer_prompt = PromptTemplate(
                template="""
                Rewrite this email to sound natural and human-written.

                Rules:
                - Use simple conversational tone
                - Avoid robotic phrasing
                - Keep it professional
                - Slightly vary sentence structure
                - Keep it concise

                Email:
                {email}
                """,
                input_variables=["email"]
            )

            humanized = llm.invoke(
                humanizer_prompt.format(email=email.content)
            )

            final_email = humanized.content

    # -------------------------------
    # OUTPUT
    # -------------------------------
    st.success("Done")

    st.subheader("Job Details")
    st.json(job)

    st.subheader("Portfolio Links")
    for l in links:
        st.write(l)

    st.subheader("Final Cold Email")
    st.text_area("Output", final_email, height=250)