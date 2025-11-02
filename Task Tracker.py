# import os
# os.environ['TCL_LIBRARY'] = r'C:\Users\User\AppData\Local\Programs\Python\Python313\tcl\tcl8.6'
# os.environ['TK_LIBRARY'] = r'C:\Users\User\AppData\Local\Programs\Python\Python313\tcl\tk8.6'
#
# import tkinter as tk
# from tkinter import messagebox, ttk
# import json
# from datetime import datetime
# # ... rest of your code
# import tkinter as tk
# from tkinter import messagebox, ttk
# import json
# from datetime import datetime

import os
import sys

# Set TCL/TK paths dynamically based on Python installation
tcl_dir = os.path.join(sys.prefix, 'tcl')
os.environ['TCL_LIBRARY'] = os.path.join(tcl_dir, 'tcl8.6')
os.environ['TK_LIBRARY'] = os.path.join(tcl_dir, 'tk8.6')

import tkinter as tk
from tkinter import messagebox, ttk
import json
from datetime import datetime
# ... rest of your code

class TaskTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Task Tracker")
        self.root.geometry("600x500")

        self.tasks = []
        self.filename = "tasks.json"

        # Load existing tasks
        self.load_tasks()

        # Create UI
        self.create_widgets()

    def create_widgets(self):
        # Title
        title_label = tk.Label(self.root, text="Task Tracker", font=("Arial", 18, "bold"))
        title_label.pack(pady=10)

        # Input frame
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10, padx=10, fill=tk.X)

        tk.Label(input_frame, text="Task:").grid(row=0, column=0, sticky=tk.W)
        self.task_entry = tk.Entry(input_frame, width=50)
        self.task_entry.grid(row=0, column=1, padx=5)
        self.task_entry.bind('<Return>', lambda e: self.add_task())

        # Buttons frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=5)

        tk.Button(button_frame, text="Add Task", command=self.add_task, bg="#4CAF50", fg="white", width=12).pack(
            side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Complete", command=self.complete_task, bg="#2196F3", fg="white", width=12).pack(
            side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Delete", command=self.delete_task, bg="#f44336", fg="white", width=12).pack(
            side=tk.LEFT, padx=5)

        # Task list frame
        list_frame = tk.Frame(self.root)
        list_frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

        # Scrollbar
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Listbox
        self.task_listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set, font=("Arial", 10),
                                       selectmode=tk.SINGLE)
        self.task_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.task_listbox.yview)

        # Status bar
        self.status_label = tk.Label(self.root, text="", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X)

        # Update display
        self.update_task_list()

    def add_task(self):
        task_text = self.task_entry.get().strip()
        if not task_text:
            messagebox.showwarning("Empty Task", "Please enter a task!")
            return

        task = {
            "id": len(self.tasks) + 1,
            "text": task_text,
            "completed": False,
            "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        self.tasks.append(task)
        self.save_tasks()
        self.task_entry.delete(0, tk.END)
        self.update_task_list()
        self.status_label.config(text=f"Task added: {task_text}")

    def complete_task(self):
        selected = self.task_listbox.curselection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a task to complete!")
            return

        index = selected[0]
        self.tasks[index]["completed"] = not self.tasks[index]["completed"]
        self.save_tasks()
        self.update_task_list()
        status = "completed" if self.tasks[index]["completed"] else "uncompleted"
        self.status_label.config(text=f"Task marked as {status}")

    def delete_task(self):
        selected = self.task_listbox.curselection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a task to delete!")
            return

        index = selected[0]
        task_text = self.tasks[index]["text"]

        if messagebox.askyesno("Confirm Delete", f"Delete task: {task_text}?"):
            del self.tasks[index]
            self.save_tasks()
            self.update_task_list()
            self.status_label.config(text=f"Task deleted: {task_text}")

    def update_task_list(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            status = "✓" if task["completed"] else "○"
            display_text = f"{status} {task['text']}"
            self.task_listbox.insert(tk.END, display_text)

            # Change color for completed tasks
            if task["completed"]:
                self.task_listbox.itemconfig(tk.END, fg="gray")

        # Update status bar with count
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t["completed"])
        self.status_label.config(text=f"Total: {total} | Completed: {completed} | Pending: {total - completed}")

    def save_tasks(self):
        try:
            with open(self.filename, 'w') as f:
                json.dump(self.tasks, f, indent=2)
        except Exception as e:
            messagebox.showerror("Save Error", f"Could not save tasks: {str(e)}")

    def load_tasks(self):
        try:
            with open(self.filename, 'r') as f:
                self.tasks = json.load(f)
        except FileNotFoundError:
            self.tasks = []
        except Exception as e:
            messagebox.showerror("Load Error", f"Could not load tasks: {str(e)}")
            self.tasks = []


if __name__ == "__main__":
    root = tk.Tk()
    app = TaskTracker(root)
    root.mainloop()