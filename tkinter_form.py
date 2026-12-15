import tkinter as tk
from tkinter import messagebox


def submit_form():
    messagebox.showinfo(
        "Submitted",
        f"Name: {name_entry.get()}\nEmail: {email_entry.get()}",
    )


root = tk.Tk()
root.title("Name and Email Form")
root.geometry("350x180")

tk.Label(root, text="Name:").grid(row=0, column=0, padx=10, pady=10, sticky="e")
name_entry = tk.Entry(root, width=30)
name_entry.grid(row=0, column=1, padx=10, pady=10)

tk.Label(root, text="Email:").grid(row=1, column=0, padx=10, pady=10, sticky="e")
email_entry = tk.Entry(root, width=30)
email_entry.grid(row=1, column=1, padx=10, pady=10)

submit_button = tk.Button(root, text="Submit", command=submit_form)
submit_button.grid(row=2, column=0, columnspan=2, pady=10)

root.mainloop()