import tkinter as tk
from tkinter import messagebox

# ---------------- MAIN WINDOW ----------------
root = tk.Tk()
root.title("To-Do List App")
root.geometry("450x550")
root.config(bg="#1e1e2f")

# ---------------- FUNCTIONS ----------------

def add_task():
    task = task_entry.get().strip()
    priority = priority_var.get()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task.")
    else:
        task_text = f"[{priority}] {task}"
        task_listbox.insert(tk.END, task_text)
        task_entry.delete(0, tk.END)
        update_task_count()

def delete_task():
    try:
        selected = task_listbox.curselection()
        task_listbox.delete(selected)
        update_task_count()
    except:
        messagebox.showwarning("Warning", "Select a task to delete.")

def mark_complete():
    try:
        selected = task_listbox.curselection()
        task = task_listbox.get(selected)
        if "✔" not in task:
            task_listbox.delete(selected)
            task_listbox.insert(tk.END, "✔ " + task)
        update_task_count()
    except:
        messagebox.showwarning("Warning", "Select a task.")

def save_tasks():
    tasks = task_listbox.get(0, tk.END)
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                task_listbox.insert(tk.END, line.strip())
        update_task_count()
    except FileNotFoundError:
        pass

def on_closing():
    save_tasks()
    root.destroy()

def update_task_count():
    count = task_listbox.size()
    task_count_label.config(text=f"Total Tasks: {count}")

def clear_all():
    confirm = messagebox.askyesno("Confirm", "Delete all tasks?")
    if confirm:
        task_listbox.delete(0, tk.END)
        update_task_count()


# ---------------- UI ----------------

# Title
title = tk.Label(root,
                 text="My To-Do List",
                 font=("Segoe UI", 20, "bold"),
                 bg="#1e1e2f",
                 fg="#e6e6e6")
title.pack(pady=15)

# Entry Frame
entry_frame = tk.Frame(root, bg="#1e1e2f")
entry_frame.pack(pady=5)

task_entry = tk.Entry(entry_frame,
                      width=30,
                      font=("Segoe UI", 12),
                      bd=2,
                      relief="groove",
                      bg="#2c2c3e",
                      fg="#ffffff",
                      insertbackground="white")
task_entry.grid(row=0, column=0, padx=5)

add_btn = tk.Button(entry_frame,
                    text="Add",
                    width=10,
                    bg="#00c853",
                    fg="white",
                    font=("Segoe UI", 10, "bold"),
                    activebackground="#00e676",
                    command=add_task)
add_btn.grid(row=0, column=1, padx=5)

priority_var = tk.StringVar()
priority_var.set("Medium")

priority_menu = tk.OptionMenu(entry_frame, priority_var, "High", "Medium", "Low")
priority_menu.config(bg="#6c63ff", fg="white", activebackground="#7c73ff")
priority_menu["menu"].config(bg="#2c2c3e", fg="white")
priority_menu.grid(row=0, column=2, padx=5)

# List Frame
list_frame = tk.Frame(root, bg="#1e1e2f")
list_frame.pack(pady=10)

scrollbar = tk.Scrollbar(list_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

task_listbox = tk.Listbox(list_frame,
                          width=40,
                          height=15,
                          font=("Segoe UI", 11),
                          bd=0,
                          highlightthickness=0,
                          bg="#2c2c3e",
                          fg="#e6e6e6",
                          selectbackground="#6c63ff",
                          selectforeground="white",
                          activestyle="none")

task_listbox.pack()

task_count_label = tk.Label(root,
                           text="Total Tasks: 0",
                           bg="#1e1e2f",
                           fg="#e6e6e6",
                           font=("Segoe UI", 10))
task_count_label.pack()

scrollbar.config(command=task_listbox.yview)
task_listbox.config(yscrollcommand=scrollbar.set)

# Action Buttons
button_frame = tk.Frame(root, bg="#1e1e2f")
button_frame.pack(pady=10)

delete_btn = tk.Button(button_frame,
                       text="Delete Task",
                       width=15,
                       bg="#d50000",
                       fg="white",
                       activebackground="#ff1744",
                       command=delete_task)
delete_btn.grid(row=0, column=0, padx=10)

complete_btn = tk.Button(button_frame,
                         text="Mark Complete",
                         width=15,
                         bg="#2962ff",
                         fg="white",
                         activebackground="#448aff",
                         command=mark_complete)
complete_btn.grid(row=0, column=1, padx=10)

clear_btn = tk.Button(button_frame,
                      text="Clear All",
                      width=15,
                      bg="#ff6d00",
                      fg="white",
                      activebackground="#ff9100",
                      command=clear_all)
clear_btn.grid(row=1, column=0, columnspan=2, pady=10)

# Footer
footer = tk.Label(root,
                  text="Stay Organized 🚀",
                  font=("Segoe UI", 10),
                  bg="#1e1e2f",
                  fg="#aaaaaa")
footer.pack(pady=10)

# ---------------- LOAD + CLOSE ----------------
load_tasks()
root.protocol("WM_DELETE_WINDOW", on_closing)

# ---------------- RUN ----------------
root.mainloop()