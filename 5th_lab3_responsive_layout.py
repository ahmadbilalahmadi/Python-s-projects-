import tkinter as tk

root = tk.Tk()
root.title("Responsive Layout")
root.geometry("450x250")

header = tk.Frame(root, bg="#2c3e50", height=50)
header.pack(fill="x")
tk.Label(
    header, text="Application Header", bg="#2c3e50", fg="white", font=("Arial", 12, "bold")
).pack(pady=12)

content = tk.Frame(root, padx=20, pady=20)
content.pack(fill="both", expand=True)

content.columnconfigure(1, weight=1)

tk.Label(content, text="Search Query:").grid(row=0, column=0, sticky="w", padx=(0, 10), pady=10)
search_entry = tk.Entry(content)
search_entry.grid(row=0, column=1, sticky="ew", pady=10)

tk.Label(content, text="Filter Tag:").grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
filter_entry = tk.Entry(content)
filter_entry.grid(row=1, column=1, sticky="ew", pady=10)

footer = tk.Frame(root, bg="#ecf0f1", height=30)
footer.pack(fill="x", side="bottom")
tk.Label(footer, text="Status: Ready", bg="#ecf0f1").pack(side="left", padx=10, pady=5)

root.mainloop()
