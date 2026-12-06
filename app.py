import streamlit as st

st.subheader("Incident Management")

status_options = [
    "New",
    "Investigating",
    "Resolved",
    "False Positive"
]

status = st.selectbox(
    "Incident Status",
    status_options
)

analyst_note = st.text_area(
    "Analyst Note",
    placeholder="Enter investigation notes..."
)

if st.button("Update Incident"):
    st.success("Incident updated successfully!")
    st.write("Status:", status)
    st.write("Analyst Note:", analyst_note)
