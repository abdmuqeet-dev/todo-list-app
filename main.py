import tkinter as tk
from tkinter import simpledialog, messagebox
import db

def refresh_tasks():
    for widget in task_frame.winfo_children():
        widget.destroy()
    tasks = db.get_tasks()
    for task_id, title, completed in tasks:
        var = tk.BooleanVar(value=bool(completed))
        cb = tk.Checkbutton(task_frame, text=title, variable=var,
                            command=lambda tid=task_id, v=var: complete_task(tid, v))
        cb.pack(anchor="w")
        del_btn = tk.Button(task_frame, text="Delete", command=lambda tid=task_id: delete_task(tid))
        del_btn.pack(anchor="e")

def add_task():
    task_title = simpledialog.askstring("Add Task", "Task description:")
    if task_title:
        db.add_task(task_title)
        refresh_tasks()

def complete_task(task_id, var):
    db.update_task(task_id, var.get())
    refresh_tasks()

def delete_task(task_id):
    if messagebox.askyesno("Delete Task", "Are you sure?"):
        db.delete_task(task_id)
        refresh_tasks()

if __name__ == "__main__":
    db.init_db()

    root = tk.Tk()
    root.title("To-Do List")
    root.geometry("350x400")

    add_btn = tk.Button(root, text="Add Task", command=add_task)
    add_btn.pack(pady=10)

    task_frame = tk.Frame(root)
    task_frame.pack(fill="both", expand=True)

    refresh_tasks()

    root.mainloop()