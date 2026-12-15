import tkinter as tk


root = tk.Tk()
root.title("Welcome")
root.geometry("400x300")

welcome_label = tk.Label(root, text="Welcome")
welcome_label.pack(pady=30)

login_button = tk.Button(root, text="Login")
login_button.pack(pady=10)

root.mainloop()