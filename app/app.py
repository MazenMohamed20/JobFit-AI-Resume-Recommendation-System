import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


from src.cv_reader import extract_text_from_pdf
from src.model import match_jobs



# =========================
# UI Config
# =========================
st.set_page_config(
    page_title="JobFit AI",
    page_icon="💼",
    layout="centered"
)

st.title("💼 JobFit AI")
st.subheader("AI-powered CV Job Recommendation System")


# =========================
# Upload CV
# =========================
uploaded_file = st.file_uploader("Upload your CV (PDF)", type=["pdf"])


if uploaded_file is not None:
    
    # Save temp file
    with open("temp_cv.pdf", "wb") as f:
        f.write(uploaded_file.read())

    # Extract text
    cv_text = extract_text_from_pdf("temp_cv.pdf") 

    st.success("CV uploaded and processed successfully!")


    # =========================
    # Get Recommendations
    # =========================
    if st.button("Get Job Matches 🚀"):

        results = match_jobs(cv_text)

        st.write("### 🔥 Top Job Matches")

        st.dataframe(results.head(10))


        # Optional: Show bar chart
        st.write("### 📊 Match Distribution")

        st.bar_chart(
            results.set_index("Job Title")["Match %"].head(10)
        )