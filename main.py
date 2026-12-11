import tkinter as tk


ROUTINE = [
    "Unpack your school bag",
    "Have a snack",
    "Finish your homework",
    "Take a short break",
    "Get ready for tomorrow",
]


def mask_except_last(text: str) -> str:
    return "*" * (len(text) - 1) + text[-1] if text else ""


def main():
    root = tk.Tk()
    root.title("After-School Routine")
    root.geometry("400x300")

    task_number = 0
    task = tk.StringVar()

    tk.Label(root, text="After-School Routine", font=("Arial", 18, "bold")).pack(
        pady=15
    )

    next_task = tk.Label(
        root,
        text=f"Next task: {ROUTINE[task_number]}",
        font=("Arial", 12),
        relief="groove",
        padx=15,
        pady=12,
        cursor="hand2",
    )
    next_task.pack(pady=8)

    tk.Label(root, text="Type a task:").pack()
    task_entry = tk.Entry(root, textvariable=task, show="*", width=35)
    task_entry.pack(pady=5)

    masked_task = tk.StringVar()
    tk.Label(root, textvariable=masked_task).pack()

    def show_last_character(*_):
        masked_task.set(mask_except_last(task.get()))

    def check_task(_event=None):
        nonlocal task_number
        if not task.get().strip():
            status.config(text="Please enter a task.", fg="red")
            return

        task_number += 1
        if task_number < len(ROUTINE):
            next_task.config(text=f"Next task: {ROUTINE[task_number]}")
            status.config(text="Task checked!", fg="green")
        else:
            next_task.config(text="Routine complete!")
            status.config(text="You finished your routine!", fg="green")
        task.set("")

    task.trace_add("write", show_last_character)
    next_task.bind("<Button-1>", check_task)
    tk.Button(root, text="Check task", command=check_task).pack(pady=8)

    status = tk.Label(root, text="")
    status.pack()

    task_entry.focus()
    root.mainloop()


if __name__ == "__main__":
    main()
