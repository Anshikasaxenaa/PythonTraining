import tkinter as tk
from tkinter import ttk, messagebox

# 1. Create Main Window
root = tk.Tk()

root.title("Registration Form")
root.geometry("500x550")
root.resizable(width=False, height=False)

# 2. Heading
header = tk.Label(root, text="Registration Form",
                  font=("Arial", 20, "bold"))
header.pack(pady=15)

# 3. Main Frame
frame = tk.Frame(root)
frame.pack(pady=10)

# 4. Name
tk.Label(frame, text="Name:").grid(row=0, column=0, padx=10, pady=10, sticky="w")

name_entry = tk.Entry(frame, width=30)
name_entry.grid(row=0, column=1, pady=10)

# 5. Email
tk.Label(frame, text="Email:").grid(row=1, column=0, padx=10, pady=10, sticky="w")

email_entry = tk.Entry(frame, width=30)
email_entry.grid(row=1, column=1, pady=10)

# 6. Mobile Number
tk.Label(frame, text="Mobile Number:").grid(row=2, column=0, padx=10, pady=10, sticky="w")

mobile_entry = tk.Entry(frame, width=30)
mobile_entry.grid(row=2, column=1, pady=10)

# 7. Age
tk.Label(frame, text="Age:").grid(row=3, column=0, padx=10, pady=10, sticky="w")

age_spinbox = tk.Spinbox(frame, from_=1, to=100, width=28)
age_spinbox.grid(row=3, column=1, pady=10)

# 8. Gender
tk.Label(frame, text="Gender:").grid(row=4, column=0, padx=10, pady=10, sticky="w")

gender = tk.StringVar(value="Male")

tk.Radiobutton(frame, text="Male",
               variable=gender, value="Male").grid(row=4, column=1)

tk.Radiobutton(frame, text="Female",
               variable=gender, value="Female").grid(row=4, column=1, sticky="e")

# 9. Hobbies
tk.Label(frame, text="Hobbies:").grid(row=5, column=0, padx=10, pady=10, sticky="w")

reading = tk.BooleanVar()
sports = tk.BooleanVar()
music = tk.BooleanVar()

tk.Checkbutton(frame, text="Reading", variable=reading).grid(row=5, column=1, sticky="w")
tk.Checkbutton(frame, text="Sports", variable=sports).grid(row=6, column=1, sticky="w")
tk.Checkbutton(frame, text="Music", variable=music).grid(row=7, column=1, sticky="w")

# 10. Address
tk.Label(frame, text="Address:").grid(row=8, column=0, padx=10, pady=10, sticky="nw")

address_text = tk.Text(frame, width=30, height=4)
address_text.grid(row=8, column=1, pady=10)

# 11. Submit Function
def submit_form():

    name = name_entry.get()
    email = email_entry.get()
    mobile_number = mobile_entry.get()
    age = age_spinbox.get()
    selected_gender = gender.get()

    address = address_text.get("1.0", tk.END).strip()

    hobbies = []

    if reading.get():
        hobbies.append("Reading")

    if sports.get():
        hobbies.append("Sports")

    if music.get():
        hobbies.append("Music")

    print("Name:", name)
    print("Email:", email)
    print("Mobile Number:", mobile_number)
    print("Age:", age)
    print("Gender:", selected_gender)
    print("Address:", address)
    print("Hobbies:", hobbies)

    messagebox.showinfo("Success", "Registration Successful!")

# 12. Submit Button
submit_button = tk.Button(root, text="Submit",
                          command=submit_form,
                          bg="green", fg="white",
                          font=("Arial", 12, "bold"))

submit_button.pack(pady=15)

# 13. Run Application
root.mainloop()