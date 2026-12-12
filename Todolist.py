import tkinter as tk
from tkinter import ttk, font
from tkcalendar import Calendar

#initialization of the application, dimension, name
root = tk.Tk()
root.title("To-Do List")
root.geometry("500x600")
root.resizable(False, False)

items = []  #list of the inputted tasks

#change of the font, determined by if the task is done or not
normal_font = font.Font(family="TkDefaultFont", size=10)
crossed_font = font.Font(family="TkDefaultFont", size=10, overstrike=True)
#Progress bar on main page
ttk.Label(root, text="Progress Bar").pack(side="top")
progress = ttk.Progressbar(root, length=400, mode="determinate")

def bar(): #changes the progress bar by task completion
    completed_count = sum(item["completed"].get() for item in items)
    progress["value"] = (completed_count / len(items) * 100 if items else 0)

progress.pack(fill="x")
#displays the tasks on the main page
task_list = ttk.Frame(root)
task_list.pack(fill="both", expand=True, padx=10, pady=10)

def reset_tasks():#button to reset all the tasks, deletes them all
    items.clear()

    for widget in task_list.winfo_children():
        widget.destroy()

    bar() #resets the progress bar
#saves the data of each new task into the list
def save_button(popup, name_entry, desc_entry, importance_chosen, due_date_entry):
    task_name = name_entry.get().strip()
    description = desc_entry.get("1.0", "end-1c").strip()
    importance = importance_chosen.get()
    due_date = due_date_entry.selection_get()

    #ensures each entry is filled out
    if not task_name:
        name_entry.focus_set()
        return
    if not description:
        desc_entry.focus_set()
        return
    if not importance:
        importance_chosen.focus_set()
        return
    if not due_date:
        due_date_entry.focus_set()
        return

    completed = tk.BooleanVar(value=False)
    #adds each task to the list
    items.append({
        "name": task_name,
        "description": description,
        "importance": importance,
        "due_date": due_date,
        "completed": completed,
    })
    #sorts the tasks by due date
    items.sort(key=lambda item: item["due_date"])
    #recalibrates the progress bar
    bar()
    #displays each new task on the main page
    def display_tasks():
        for widget in task_list.winfo_children():
            widget.destroy()
        #positioning of the tasks
        for item in items:
            row = ttk.Frame(task_list)
            row.pack(fill="x", pady=6)
            #formating of the tasks
            task_label = ttk.Label(row, text=item["name"])
            task_label.config(
                font=crossed_font if item["completed"].get() else normal_font
            )
            #if the task is completed, it is crossed out
            def toggle_task(item=item, label=task_label):
                label.config(
                    font=crossed_font if item["completed"].get() else normal_font
                )
                bar() #progress bar is modified
        #placement
            ttk.Checkbutton(
                row,
                variable=item["completed"],
                command=toggle_task
            ).pack(side="left")

            task_label.pack(side="left")

            details_row = ttk.Frame(task_list)
            details_row.pack(anchor="w", padx=28)

            ttk.Label(details_row, text=f'{item["description"]} |').pack(side="left")
            #adding different colours to each importance levels
            importance_colours = {
                "Low":"green",
                "Medium": "orange",
                "High": "red"}
            tk.Label(
                details_row,
                text=item["importance"],
                fg=importance_colours.get(item["importance"], "black")
            ).pack(side="left")

            ttk.Label(
                details_row,
                text=f' | Due: {item["due_date"]}'
            ).pack(side="left")

    display_tasks()

    popup.destroy()

#Defining the "Add Task" button
def add_item():
    popup = tk.Toplevel(root)
    popup.title("Add Task")
    popup.geometry("400x425")
    popup.resizable(False, False)
    #defining the name entry with a title and box to write
    ttk.Label(popup, text="Task Name: ").grid(row=0, column=0, sticky="W", pady=10)
    name_entry = ttk.Entry(popup)
    name_entry.grid(row=0, column=1, sticky="ew", pady=10)
    #defining the description entry with a title and a box to write
    ttk.Label(popup, text="Task Description: ").grid(row=1, column=0, sticky="W", pady=10)
    desc_entry = tk.Text(popup, width=35, height=4)
    desc_entry.grid(row=1, column=1, sticky="ew", pady=10)
    #asking for importance level, with dropbox options low, medium, high
    ttk.Label(popup, text="Importance Level: ").grid(row=2, column=0, sticky="W", pady=10)
    n = tk.StringVar()
    importance_chosen = ttk.Combobox(popup, width=35, textvariable=n)
    importance_chosen['values'] = ('Low', 'Medium', 'High')
    importance_chosen.grid(row=2, column=1, sticky="ew", pady=10)
    #calendar to choose the due date
    ttk.Label(popup, text="Due Date: ").grid(row=3, column=0, sticky="W", pady=10)
    due_date_entry = Calendar(popup, date_pattern="yyyy-mm-dd")
    due_date_entry.grid(row=3, column=1, pady=10)
    #adding the save button
    ttk.Button(popup, text="Save", command=lambda: save_button(
        popup, name_entry, desc_entry, importance_chosen, due_date_entry)
               ).grid(row=4, column=1, sticky="E", pady=10)
#placement of the buttons on the main page
add_item_button = ttk.Button(root, text="Add Task", command=add_item)
add_item_button.place(relx=0.98, rely=0.09, anchor="ne")
reset_task_button = ttk.Button(root, text="Reset", command=reset_tasks)
reset_task_button.place(relx=0.98, rely=0.16, anchor="ne")
root.mainloop()