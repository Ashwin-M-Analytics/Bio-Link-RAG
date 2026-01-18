import streamlit as st
import biolink_engine as engine

st.set_page_config(page_title="Bio-Link AI", page_icon="🩺")

st.title("🩺 Bio-Link: Clinical Trial Intelligence")
st.markdown("---")

st.sidebar.header("Patient Profile")
patient_case = st.sidebar.text_area(
    "Enter Case Details:", 
    placeholder="e.g., 65yo male, Stage 3 NSCLC, EGFR mutation..."
)

st.write("### Analysis Results")
if st.sidebar.button("Analyze & Match"):
    if patient_case:
        with st.spinner("Searching trials and generating report..."):
            report = engine.search_and_analyze(patient_case)
            st.success("Analysis Complete!")
            st.markdown(report)
    else:
        st.warning("Please enter patient details first.")