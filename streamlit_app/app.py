import streamlit as st
import requests
import os

# API URL from environment variable (set in docker-compose)
API_URL = os.getenv("API_URL", "http://localhost:5000")

st.title("📄 Plagiarism Checker (Flask + Streamlit + Docker)")

st.markdown("Upload two text files to compare plagiarism.")

original_file = st.file_uploader("Upload Original File", type=["txt"])
submission_file = st.file_uploader("Upload Submitted File", type=["txt"])

if st.button("Check Plagiarism") and original_file and submission_file:

    with st.spinner("Processing..."):

        files = {
            "original": original_file,
            "submission": submission_file
        }

        try:
            response = requests.post(f"{API_URL}/check", files=files)
        except Exception as e:
            st.error(f"Failed to connect to API: {e}")
            st.stop()

        if response.status_code != 200:
            st.error("API Error")
            st.write(response.text)
            st.stop()

        data = response.json()

        st.metric("Similarity Score", f"{data['similarity_score'] * 100:.2f}%")
        st.metric("Plagiarism Probability", f"{data['probability'] * 100:.2f}%")

        if data["plagiarized"]:
            st.error("🔴 Plagiarism Detected")
        else:
            st.success("🟢 No Plagiarism Found")

        st.subheader("📌 Highlighted Original Text")
        st.markdown(data["highlighted_original"], unsafe_allow_html=True)

        st.subheader("📌 Highlighted Submission Text")
        st.markdown(data["highlighted_submission"], unsafe_allow_html=True)
