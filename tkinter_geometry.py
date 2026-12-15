import tkinter as tk


root = tk.Tk()
root.title("Welcome")
root.geometry("400x300")

welcome_button = tk.Button(root, text="Welcome")
welcome_button.pack(pady=10)

login_button = tk.Button(root, text="Login")
login_button.pack(pady=10)

register_button = tk.Button(root, text="Register")
register_button.pack(pady=10)

root.mainloop()