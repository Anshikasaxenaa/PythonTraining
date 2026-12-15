import tkinter as tk
root = tk.Tk()
root.title("Tkinter Hierarchy")
root.geometry("300x300")

frame1 = tk.Frame(root, borderwidth=2, relief="solid", padx=20, pady=10)
frame1.pack(pady=10)

label1 = tk.Label(frame1, text="Label in Frame1")
label1.pack(pady=5)

button1 = tk.Button(frame1, text="Button in Frame1")
button1.pack(pady=5)

frame2 = tk.Frame(root, borderwidth=2, relief="solid", padx=20, pady=10)
frame2.pack(pady=10)

label2 = tk.Label(frame2, text="Label in Frame2")
label2.pack(pady=5)

button2 = tk.Button(frame2, text="Button in Frame2")
button2.pack(pady=5)

root.mainloop()