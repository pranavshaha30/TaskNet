import sqlite3

DATABASE = "tasknet.db"

def connect():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    create_table(connection)
    return connection

def create_table(connection):
    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            subject TEXT NOT NULL,
            due_date TEXT,
            priority TEXT DEFAULT 'Medium',
            notes TEXT DEFAULT '',
            completed INTEGER DEFAULT 0
        )
    """)
    connection.commit()

def get_tasks():
    connection = connect()
    tasks = [dict(row) for row in connection.execute(
        "SELECT * FROM tasks ORDER BY completed, due_date, id DESC"
    )]
    connection.close()
    return tasks

def add_task(data):
    connection = connect()
    connection.execute(
        "INSERT INTO tasks(title,subject,due_date,priority,notes) VALUES(?,?,?,?,?)",
        (data["title"], data["subject"], data.get("due_date") or None,
         data.get("priority", "Medium"), data.get("notes", ""))
    )
    connection.commit()
    connection.close()

def update_task(task_id, data):
    connection = connect()
    connection.execute(
        "UPDATE tasks SET title=?,subject=?,due_date=?,priority=?,notes=? WHERE id=?",
        (data["title"], data["subject"], data.get("due_date") or None,
         data.get("priority", "Medium"), data.get("notes", ""), task_id)
    )
    connection.commit()
    connection.close()

def toggle_task(task_id):
    connection = connect()
    connection.execute("UPDATE tasks SET completed=1-completed WHERE id=?", (task_id,))
    connection.commit()
    connection.close()

def delete_task(task_id):
    connection = connect()
    connection.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    connection.commit()
    connection.close()
