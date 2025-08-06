# AI-Powered Task Management Dashboard

# Required Libraries
import streamlit as st
import pandas as pd
import uuid
import datetime

# Title
st.title("AI-Powered Task Management Dashboard")

# Sidebar - Task Entry
st.sidebar.header("Add New Task")

task_title = st.sidebar.text_input("Task Title")
task_description = st.sidebar.text_area("Task Description")
task_priority = st.sidebar.selectbox("Priority", ["Low", "Medium", "High"])
task_deadline = st.sidebar.date_input("Deadline", datetime.date.today())
add_task = st.sidebar.button("Add Task")

# Initialize session state
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Add new task
if add_task and task_title:
    task_id = str(uuid.uuid4())[:8]
    task = {
        "ID": task_id,
        "Title": task_title,
        "Description": task_description,
        "Priority": task_priority,
        "Deadline": task_deadline,
        "Status": "Pending"
    }
    st.session_state.tasks.append(task)
    st.success("Task added successfully!")

# Convert to DataFrame
tasks_df = pd.DataFrame(st.session_state.tasks)

# Display Dashboard
st.subheader("Your Tasks")

if not tasks_df.empty:
    # Filters
    status_filter = st.selectbox("Filter by Status", ["All"] + tasks_df["Status"].unique().tolist())
    priority_filter = st.multiselect("Filter by Priority", options=tasks_df["Priority"].unique().tolist(), default=tasks_df["Priority"].unique().tolist())

    filtered_df = tasks_df.copy()
    if status_filter != "All":
        filtered_df = filtered_df[filtered_df["Status"] == status_filter]
    if priority_filter:
        filtered_df = filtered_df[filtered_df["Priority"].isin(priority_filter)]

    st.dataframe(filtered_df)

    # Update Status
    st.subheader("Update Task Status")
    task_to_update = st.selectbox("Select Task", options=filtered_df["ID"])
    new_status = st.selectbox("New Status", ["Pending", "In Progress", "Completed"])
    if st.button("Update Status"):
        for task in st.session_state.tasks:
            if task["ID"] == task_to_update:
                task["Status"] = new_status
        st.success("Task status updated!")

else:
    st.info("No tasks added yet. Use the sidebar to add a new task.")
