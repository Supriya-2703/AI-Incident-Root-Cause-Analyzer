import streamlit as st
import requests
import plotly.express as px
import pandas as pd

st.set_page_config(
    page_title="AI Incident RCA",
    layout="wide"
)

st.title("🚨 AI Incident Root Cause Analyzer")

uploaded_file = st.file_uploader(
    "Upload Log File",
    type=["txt", "log"]
)

if uploaded_file:

    with st.spinner("Analyzing logs..."):

        response = requests.post(
            "http://127.0.0.1:8000/analyze",
            files={"file": uploaded_file}
        )

    st.write("Status Code:", response.status_code)

    if response.status_code == 200:

        result = response.json()

        analysis = result.get("analysis", "No analysis found")
        severity = result.get("severity", "Unknown")

        st.subheader("🔥 Severity")

        if severity == "Critical":
            st.error(severity)

        elif severity == "High":
            st.warning(severity)

        elif severity == "Medium":
            st.info(severity)

        else:
            st.success(severity)

        st.subheader("📌 AI Analysis")
        st.write(analysis)

        st.download_button(
            label="📥 Download Report",
            data=str(analysis),
            file_name="incident_report.txt",
            mime="text/plain"
        )

        st.subheader("📊 Incident Analytics")

        df = pd.DataFrame({
            "Severity": [severity],
            "Count": [1]
        })

        fig = px.pie(
            df,
            names="Severity",
            values="Count",
            title="Incident Severity Distribution"
        )

        st.plotly_chart(fig)

    else:
        st.error("Backend Error")
        st.text(response.text)