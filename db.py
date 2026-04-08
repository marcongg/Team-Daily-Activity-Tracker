import sqlite3
from datetime import datetime, UTC

DB_NAME = "Team_Activity.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor ()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS activity_history(
            history_id INTEGER PRIMARY KEY AUTOINCREMENT,
            activity_id INTEGER NOT NULL,
            action_type TEXT NOT NULL,
            employee_name TEXT,
            activity_date TEXT,
            category TEXT,
            task_type TEXT,
            task_name TEXT,
            duration_hour TEXT,
            notes TEXT,
            action_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def add_activity(employee_name,
            activity_date,
            category,
            task_type,
            task_name,
            duration_hour,
            notes):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO activities (
            employee_name,
            activity_date,
            category,
            task_type,
            task_name,
            duration_hour,
            notes,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (employee_name,
            activity_date,
            category,
            task_type,
            task_name,
            duration_hour,
            notes,
            datetime.now(UTC).isoformat())
                   )
    conn.commit()
    conn.close()

def get_all_activities():
    conn = get_connection()
    rows = conn.execute("""
        SELECT * FROM activities
        ORDER BY activity_date DESC, id DESC
        """).fetchall()

    conn.close()
    return rows

def get_activity_history():
    conn = get_connection()
    rows = conn.execute("""
        SELECT * FROM activity_history
        ORDER BY action_at DESC, history_id DESC
    """).fetchall()
    conn.close()
    return rows

def get_activity_by_id(activity_id):
    conn = get_connection()
    row = conn.execute("""
        SELECT * FROM activities
        WHERE id = ?
    """, (activity_id,)).fetchone()
    conn.close()
    return row

def update_activity(activity_id,
                    employee_name,
                    activity_date,
                    category,
                    task_type,
                    task_name,
                    duration_hour,
                    notes):
    old_row = get_activity_by_id(activity_id)

    if old_row:
        add_activity_history(activity_id, "AMEND", old_row)

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE activities
        SET employee_name = ?,
            activity_date = ?,
            category = ?,
            task_type = ?,
            task_name = ?,
            duration_hour = ?,
            notes = ?
        WHERE id = ?
    """, (
        employee_name,
        activity_date,
        category,
        task_type,
        task_name,
        duration_hour,
        notes,
        activity_id
    ))
    conn.commit()
    conn.close()

def delete_activity(activity_id):
    row = get_activity_by_id(activity_id)

    if row:
        add_activity_history(activity_id, "DELETE", row)

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        DELETE FROM activities
        WHERE id = ?
    """, (activity_id,))
    conn.commit()
    conn.close()

def search_activities(keyword):
    conn = get_connection()
    rows = conn.execute("""
        SELECT * FROM activities
        WHERE employee_name LIKE ?
           OR activity_date LIKE ?
           OR category LIKE ?
           OR task_type LIKE ?
           OR task_name LIKE ?
           OR notes LIKE ?
        ORDER BY activity_date DESC, id DESC
    """, (
        f"%{keyword}%",
        f"%{keyword}%",
        f"%{keyword}%",
        f"%{keyword}%",
        f"%{keyword}%",
        f"%{keyword}%"
    )).fetchall()
    conn.close()
    return rows

def add_activity_history(activity_id, action_type, row):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO activity_history (
            activity_id,
            action_type,
            employee_name,
            activity_date,
            category,
            task_type,
            task_name,
            duration_hour,
            notes,
            action_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        activity_id,
        action_type,
        row["employee_name"],
        row["activity_date"],
        row["category"],
        row["task_type"],
        row["task_name"],
        row["duration_hour"],
        row["notes"],
        datetime.now(UTC).isoformat()
    ))
    conn.commit()
    conn.close()