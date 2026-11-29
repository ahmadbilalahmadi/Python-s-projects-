import tkinter as tk


class ProfileFormApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Profile Form")
        self.root.geometry("450x400")
        self.root.minsize(380, 350)

        self.create_widgets()

    def create_widgets(self):
        header_frame = tk.Frame(self.root, bg="#2c3e50", pady=12)
        header_frame.pack(fill="x")

        tk.Label(
            header_frame,
            text="Student Profile Form",
            bg="#2c3e50",
            fg="white",
            font=("Arial", 14, "bold"),
        ).pack()

        form_frame = tk.Frame(self.root, padx=20, pady=15)
        form_frame.pack(fill="both", expand=True)
        form_frame.columnconfigure(1, weight=1)

        tk.Label(form_frame, text="Full Name:").grid(row=0, column=0, sticky="e", padx=(0, 10), pady=6)
        self.full_name_entry = tk.Entry(form_frame)
        self.full_name_entry.grid(row=0, column=1, sticky="ew", pady=6)

        tk.Label(form_frame, text="Student ID:").grid(row=1, column=0, sticky="e", padx=(0, 10), pady=6)
        self.student_id_entry = tk.Entry(form_frame)
        self.student_id_entry.grid(row=1, column=1, sticky="ew", pady=6)

        tk.Label(form_frame, text="Email:").grid(row=2, column=0, sticky="e", padx=(0, 10), pady=6)
        self.email_entry = tk.Entry(form_frame)
        self.email_entry.grid(row=2, column=1, sticky="ew", pady=6)

        tk.Label(form_frame, text="Phone:").grid(row=3, column=0, sticky="e", padx=(0, 10), pady=6)
        self.phone_entry = tk.Entry(form_frame)
        self.phone_entry.grid(row=3, column=1, sticky="ew", pady=6)

        tk.Label(form_frame, text="Address:").grid(row=4, column=0, sticky="ne", padx=(0, 10), pady=6)
        self.address_text = tk.Text(form_frame, height=4, width=25, font=("Arial", 10))
        self.address_text.grid(row=4, column=1, sticky="nsew", pady=6)
        form_frame.rowconfigure(4, weight=1)

        actions_frame = tk.Frame(self.root, padx=20, pady=10)
        actions_frame.pack(fill="x")

        btn_container = tk.Frame(actions_frame)
        btn_container.pack()

        save_btn = tk.Button(btn_container, text="Save", width=12, command=self.save_profile)
        save_btn.pack(side="left", padx=8)

        clear_btn = tk.Button(btn_container, text="Clear", width=12, command=self.clear_profile)
        clear_btn.pack(side="left", padx=8)

        self.status_label = tk.Label(actions_frame, text="", fg="green", font=("Arial", 10, "italic"))
        self.status_label.pack(pady=(8, 0))

    def save_profile(self):
        full_name = self.full_name_entry.get().strip()
        student_id = self.student_id_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()
        address = self.address_text.get("1.0", tk.END).strip()

        print("=== Saved Profile ===")
        print(f"Full Name  : {full_name}")
        print(f"Student ID : {student_id}")
        print(f"Email      : {email}")
        print(f"Phone      : {phone}")
        print(f"Address    : {address}")
        print("=====================
")

        self.status_label.config(text="Profile saved successfully!", fg="green")

    def clear_profile(self):
        self.full_name_entry.delete(0, tk.END)
        self.student_id_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.address_text.delete("1.0", tk.END)
        self.status_label.config(text="Form cleared.", fg="#555555")
        self.full_name_entry.focus()


if __name__ == "__main__":
    root = tk.Tk()
    app = ProfileFormApp(root)
    root.mainloop()
