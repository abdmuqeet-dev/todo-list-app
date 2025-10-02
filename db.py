import sqlite3

DB_NAME = "tasks.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    with get_connection() as conn:
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                completed BOOLEAN NOT NULL DEFAULT 0
            )
        ''')
        conn.commit()

def add_task(title):
    with get_connection() as conn:
        c = conn.cursor()
        c.execute("INSERT INTO tasks (title, completed) VALUES (?, 0)", (title,))
        conn.commit()

def get_tasks():
    with get_connection() as conn:
        c = conn.cursor()
        c.execute("SELECT id, title, completed FROM tasks")
        return c.fetchall()

def update_task(task_id, completed):
    with get_connection() as conn:
        c = conn.cursor()
        c.execute("UPDATE tasks SET completed = ? WHERE id = ?", (completed, task_id))
        conn.commit()

def delete_task(task_id):
    with get_connection() as conn:
        c = conn.cursor()
        c.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()