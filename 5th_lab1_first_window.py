import tkinter as tk

root = tk.Tk()
root.title("Advanced Programming Lab")

root.geometry("400x300")
root.minsize(300, 200)

heading = tk.Label(
    root, 
    text="Welcome to GUI Programming", 
    font=("Arial", 16, "bold"),
    pady=15
)
heading.pack()

button_region = tk.Frame(root, bg="#e0e0e0", padx=10, pady=10)
button_region.pack(fill="x", padx=20, pady=10)

btn1 = tk.Button(button_region, text="Action 1")
btn1.pack(fill="x", pady=5)

btn2 = tk.Button(button_region, text="Action 2")
btn2.pack(fill="x", pady=5)

btn3 = tk.Button(button_region, text="Action 3")
btn3.pack(fill="x", pady=5)

root.mainloop()
