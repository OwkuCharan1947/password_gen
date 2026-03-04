import tkinter as tk
from logic import generate_password

def create_password():
    try:
        length = int(entry.get())
        pwd = generate_password(length)
        result.set(pwd)
    except:
        result.set("Enter valid number")

root = tk.Tk()
root.title("Password Generator")

tk.Label(root, text="Enter Password Length").pack()

entry = tk.Entry(root)
entry.pack()

result = tk.StringVar()

tk.Button(root, text="Generate Password", command=create_password).pack()

tk.Entry(root, textvariable=result, width=40).pack()

root.mainloop()