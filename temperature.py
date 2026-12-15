import tkinter as tk


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def convert_to_fahrenheit():
    try:
        temperature = float(entry_celsius.get())
        label_fahrenheit.config(text=f"{celsius_to_fahrenheit(temperature):.1f} °F")
    except ValueError:
        label_fahrenheit.config(text="Enter a valid number")


def convert_to_celsius():
    try:
        temperature = float(entry_fahrenheit.get())
        label_celsius.config(text=f"{fahrenheit_to_celsius(temperature):.1f} °C")
    except ValueError:
        label_celsius.config(text="Enter a valid number")


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Temperature Converter")

    tk.Label(root, text="Celsius:").grid(row=0, column=0, padx=10, pady=5)
    entry_celsius = tk.Entry(root)
    entry_celsius.grid(row=0, column=1, padx=10, pady=5)
    tk.Button(root, text="Convert to Fahrenheit", command=convert_to_fahrenheit).grid(
        row=0, column=2, padx=10, pady=5
    )
    label_fahrenheit = tk.Label(root, text="")
    label_fahrenheit.grid(row=0, column=3, padx=10, pady=5)

    tk.Label(root, text="Fahrenheit:").grid(row=1, column=0, padx=10, pady=5)
    entry_fahrenheit = tk.Entry(root)
    entry_fahrenheit.grid(row=1, column=1, padx=10, pady=5)
    tk.Button(root, text="Convert to Celsius", command=convert_to_celsius).grid(
        row=1, column=2, padx=10, pady=5
    )
    label_celsius = tk.Label(root, text="")
    label_celsius.grid(row=1, column=3, padx=10, pady=5)

    root.mainloop()