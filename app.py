import streamlit as st
import pandas as pd
from db import (
    init_db,
    add_activity,
    get_all_activities,
    search_activities,
    get_activity_by_id,
    update_activity,
    delete_activity,
    get_activity_history
)

init_db()

st.set_page_config(page_title='Team Daily Activity Tracker', layout='wide')
PREDEFINED_TASK = {
    "Admin": ["Email", "Documentation", "Internal Corordination"],
    "Internal Meeting": ["Team Meeting", "121 Meeting", "Project Meeting"],
    "Other": ["Other Task"]
}

CATEGORIES = list(PREDEFINED_TASK.keys())

st.title("Team Daily Activity Tracker")
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Add",
    "Look Up ",
    "Overview",
    "Amend/Delete",
    "History"
])

with tab1:
    st.subheader("Add Daily Activity")
    category = st.selectbox("Category", CATEGORIES)
    task_type = st.selectbox("Task Type", ["Predefined Task", "Other"])

    with st.form("activity_form"):
        employee_name = st.text_input("Employee Name")
        activity_date = st.date_input("Activity Date")

        if task_type == "Predefined Task":
            task_name = st.selectbox("Task Name", PREDEFINED_TASK[category])
        else:
            task_name = st.text_input("Task Name")
        duration_hour = st.number_input("Duration Hours")
        notes = st.text_area("Notes / Details")
        submitted = st.form_submit_button("Save Activity")

    if submitted:
        add_activity(
            employee_name = employee_name,
            activity_date = str(activity_date),
            category = category,
            task_type = task_type,
            task_name = task_name,
            duration_hour = duration_hour,
            notes = notes
        )
        st.success("Activity saved successfully!")

with tab2:
    st.subheader("Look Up Daily Activity")
    keyword = st.text_input("Enter keyword to search")

    if keyword:
        rows = search_activities(keyword)
        df = pd.DataFrame([dict(row) for row in rows])

        if not df.empty:
            st.dataframe(df)
        else:
            st.warning("No matching activity found")

with tab3:
    st.subheader("Activity Overview")

    rows = get_all_activities()
    df = pd.DataFrame([dict(row) for row in rows])
    st.dataframe(df)

with tab4:
    st.subheader("Amendment / Delete Activity")

    if not df.empty:
        st.dataframe(df)

        activity_ids = df["id"].tolist()
        selected_id = st.selectbox("Select Activity ID", activity_ids)

        selected_row = get_activity_by_id(selected_id)

        if selected_row:
            with st.form("edit_activity_form"):
                edit_employee_name = st.text_input("Employee Name", value=selected_row["employee_name"])
                edit_activity_date = st.text_input("Activity Date", value=selected_row["activity_date"])

                edit_category = st.selectbox(
                    "Category",
                    CATEGORIES,
                    index=CATEGORIES.index(selected_row["category"])
                )

                edit_task_type = st.selectbox(
                    "Task Type",
                    ["Predefined Task", "Other"],
                    index=["Predefined Task", "Other"].index(selected_row["task_type"])
                )

                if edit_task_type == "Predefined Task":
                    task_options = PREDEFINED_TASK[edit_category]
                    task_index = 0
                    if selected_row["task_name"] in task_options:
                        task_index = task_options.index(selected_row["task_name"])
                    edit_task_name = st.selectbox("Task Name", task_options, index=task_index)
                else:
                    edit_task_name = st.text_input("Task Name", value=selected_row["task_name"])

                edit_duration_hour = st.number_input(
                    "Duration Hours",
                    value=float(selected_row["duration_hour"])
                )

                edit_notes = st.text_area("Notes / Details", value=selected_row["notes"] or "")

                update_submitted = st.form_submit_button("Update Activity")

            if update_submitted:
                update_activity(
                    activity_id=selected_id,
                    employee_name=edit_employee_name,
                    activity_date=edit_activity_date,
                    category=edit_category,
                    task_type=edit_task_type,
                    task_name=edit_task_name,
                    duration_hour=edit_duration_hour,
                    notes=edit_notes
                )
                st.success("Activity updated successfully!")

            st.write("### Delete Activity")
            confirm_delete = st.checkbox("I confirm to delete this activity")

            if confirm_delete and st.button("Delete Selected Activity"):
                delete_activity(selected_id)
                st.success("Activity deleted successfully!")
    else:
        st.info("No activities found.")

with tab5:
    st.subheader("Amendment / Delete History")

    history_rows = get_activity_history()
    history_df = pd.DataFrame([dict(row) for row in history_rows])

    if not history_df.empty:
        st.dataframe(history_df)
    else:
        st.info("No history found.")