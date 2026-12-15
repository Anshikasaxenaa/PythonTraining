import tkinter as tk


def enter_key(event):
    label.config(text=f"You entered: {entry.get()}")
    return "break"


def escape_key(event):
    root.destroy()


root = tk.Tk()
root.title("Keyboard Shortcuts")
root.geometry("400x180")

label = tk.Label(root, text="Type in the entry and press Enter to submit:")
label.pack(pady=(20, 8))

entry = tk.Entry(root, width=35)
entry.pack(pady=5)
entry.focus_set()

# shortcuts_label = tk.Label(
#     root,
#     text="Enter: Submit    Esc: Exit",
# )
# shortcuts_label.pack(pady=12)

root.bind("<Return>", enter_key)
root.bind("<Escape>", escape_key)

root.mainloop()