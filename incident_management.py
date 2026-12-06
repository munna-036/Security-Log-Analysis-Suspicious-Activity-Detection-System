import streamlit as st
import pandas as pd
import sqlite3

from database import (
    create_database,
    add_incident,
    get_incidents,
    update_incident
)

# -----------------------------------
# DATABASE
# -----------------------------------

create_database()

# -----------------------------------
# PAGE
# -----------------------------------

st.set_page_config(
    page_title="Incident Management",
    layout="wide"
)

st.title("Security Incident Management")

st.write(
    "Manage suspicious security alerts, update incident status, "
    "add analyst notes and generate incident reports."
)

# -----------------------------------
# SAMPLE ALERTS
# -----------------------------------

sample_alerts = [
    (
        "ALT-001",
        "2026-12-06 10:30:00",
        "Repeated Failed Logins",
        "admin",
        "192.168.1.20",
        "High",
        "5 failed login attempts detected"
    ),

    (
        "ALT-002",
        "2026-12-06 11:15:00",
        "Unusual Login Time",
        "user1",
        "192.168.1.30",
        "Medium",
        "Successful login outside normal working hours"
    ),

    (
        "ALT-003",
        "2026-12-06 12:00:00",
        "Multiple Source IPs",
        "user1",
        "192.168.1.40",
        "Medium",
        "Same user detected from multiple IP addresses"
    )
]

# Add sample alerts only once
for alert in sample_alerts:
    add_incident(*alert)

# -----------------------------------
# LOAD INCIDENTS
# -----------------------------------

data = get_incidents()

columns = [
    "Database ID",
    "Alert ID",
    "Timestamp",
    "Rule",
    "Username",
    "Source IP",
    "Severity",
    "Evidence",
    "Status",
    "Analyst Note"
]

df = pd.DataFrame(data, columns=columns)

# -----------------------------------
# SUMMARY
# -----------------------------------

st.subheader("Incident Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Incidents",
    len(df)
)

col2.metric(
    "High Severity",
    len(df[df["Severity"] == "High"])
)

col3.metric(
    "Investigating",
    len(df[df["Status"] == "Investigating"])
)

col4.metric(
    "Resolved",
    len(df[df["Status"] == "Resolved"])
)

# -----------------------------------
# FILTER
# -----------------------------------

st.subheader("Filter Incidents")

filter_col1, filter_col2 = st.columns(2)

with filter_col1:

    severity_filter = st.selectbox(
        "Filter by Severity",
        ["All", "Low", "Medium", "High", "Critical"]
    )

with filter_col2:

    status_filter = st.selectbox(
        "Filter by Status",
        [
            "All",
            "New",
            "Investigating",
            "Resolved",
            "False Positive"
        ]
    )

filtered_df = df.copy()

if severity_filter != "All":
    filtered_df = filtered_df[
        filtered_df["Severity"] == severity_filter
    ]

if status_filter != "All":
    filtered_df = filtered_df[
        filtered_df["Status"] == status_filter
    ]

st.dataframe(
    filtered_df,
    use_container_width=True
)

# -----------------------------------
# INCIDENT UPDATE
# -----------------------------------

st.subheader("Update Incident")

alert_ids = df["Alert ID"].tolist()

selected_alert = st.selectbox(
    "Select Alert",
    alert_ids
)

selected_row = df[
    df["Alert ID"] == selected_alert
].iloc[0]

st.write("Rule:", selected_row["Rule"])
st.write("User:", selected_row["Username"])
st.write("Source IP:", selected_row["Source IP"])
st.write("Severity:", selected_row["Severity"])
st.write("Evidence:", selected_row["Evidence"])

new_status = st.selectbox(
    "Incident Status",
    [
        "New",
        "Investigating",
        "Resolved",
        "False Positive"
    ]
)

analyst_note = st.text_area(
    "Analyst Note",
    placeholder="Enter investigation notes..."
)

if st.button("Update Incident"):

    update_incident(
        selected_alert,
        new_status,
        analyst_note
    )

    st.success(
        f"{selected_alert} updated successfully!"
    )

    st.rerun()

# -----------------------------------
# EXPORT REPORT
# -----------------------------------

st.subheader("Incident Report")

report_df = pd.DataFrame(
    get_incidents(),
    columns=columns
)

csv_report = report_df.to_csv(index=False)

st.download_button(
    label="Download Incident Report",
    data=csv_report,
    file_name="incident_report.csv",
    mime="text/csv"
)

st.success("Incident Management module ready.")
