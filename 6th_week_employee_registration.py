import csv
import os
import tkinter as tk
from tkinter import messagebox


class EmployeeRegistrationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Employee Registration System")
        self.root.geometry("540x520")
        self.root.minsize(460, 460)

        self.title_font = ("Segoe UI", 16, "bold")
        self.subtitle_font = ("Segoe UI", 9, "italic")
        self.label_font = ("Segoe UI", 10, "bold")
        self.entry_font = ("Segoe UI", 10)
        self.status_font = ("Segoe UI", 9)

        self.csv_file = "employees.csv"

        self.create_header_frame()
        self.create_form_frame()
        self.create_actions_frame()
        self.create_status_frame()

    def build_logo(self):
        if os.path.exists("logo.png"):
            return tk.PhotoImage(file="logo.png")
        img = tk.PhotoImage(width=44, height=44)
        img.put("#1e88e5", to=(0, 0, 44, 44))
        img.put("#ffffff", to=(10, 10, 34, 15))
        img.put("#ffffff", to=(10, 20, 28, 25))
        img.put("#ffffff", to=(10, 30, 34, 35))
        return img

    def create_header_frame(self):
        self.header_frame = tk.Frame(self.root, bg="#1b263b", padx=18, pady=12)
        self.header_frame.pack(fill="x")

        self.logo_image = self.build_logo()
        logo_label = tk.Label(self.header_frame, image=self.logo_image, bg="#1b263b")
        logo_label.pack(side="left", padx=(0, 14))

        text_box = tk.Frame(self.header_frame, bg="#1b263b")
        text_box.pack(side="left", fill="x", expand=True)

        tk.Label(
            text_box,
            text="Employee Registration Portal",
            font=self.title_font,
            bg="#1b263b",
            fg="#ffffff",
            anchor="w",
        ).pack(fill="x")

        tk.Label(
            text_box,
            text="Human Resources Onboarding & Records",
            font=self.subtitle_font,
            bg="#1b263b",
            fg="#cbd5e1",
            anchor="w",
        ).pack(fill="x")

    def create_form_frame(self):
        self.form_frame = tk.Frame(self.root, padx=22, pady=16)
        self.form_frame.pack(fill="both", expand=True)

        self.form_frame.columnconfigure(1, weight=1)
        self.form_frame.rowconfigure(5, weight=1)

        fields = [
            ("Employee ID:", "emp_id"),
            ("Full Name:", "name"),
            ("Email:", "email"),
            ("Phone:", "phone"),
            ("Position:", "position"),
        ]

        self.entries = {}
        for row_idx, (label_text, key) in enumerate(fields):
            tk.Label(
                self.form_frame,
                text=label_text,
                font=self.label_font,
                anchor="e",
            ).grid(row=row_idx, column=0, sticky="e", padx=(0, 12), pady=6)

            entry = tk.Entry(self.form_frame, font=self.entry_font)
            entry.grid(row=row_idx, column=1, sticky="ew", pady=6)
            self.entries[key] = entry

        tk.Label(
            self.form_frame,
            text="Address:",
            font=self.label_font,
            anchor="ne",
        ).grid(row=5, column=0, sticky="ne", padx=(0, 12), pady=6)

        address_container = tk.Frame(self.form_frame)
        address_container.grid(row=5, column=1, sticky="nsew", pady=6)
        address_container.columnconfigure(0, weight=1)
        address_container.rowconfigure(0, weight=1)

        self.address_text = tk.Text(
            address_container,
            height=4,
            font=self.entry_font,
            wrap="word",
        )
        self.address_text.grid(row=0, column=0, sticky="nsew")

        scrollbar = tk.Scrollbar(address_container, command=self.address_text.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.address_text.config(yscrollcommand=scrollbar.set)

    def create_actions_frame(self):
        self.actions_frame = tk.Frame(self.root, padx=22, pady=10)
        self.actions_frame.pack(fill="x")

        btn_container = tk.Frame(self.actions_frame)
        btn_container.pack(anchor="e")

        tk.Button(
            btn_container,
            text="Save",
            font=self.label_font,
            bg="#1e88e5",
            fg="#ffffff",
            width=10,
            command=self.save_employee,
        ).pack(side="left", padx=5)

        tk.Button(
            btn_container,
            text="Clear",
            font=self.label_font,
            width=10,
            command=self.clear_form,
        ).pack(side="left", padx=5)

        tk.Button(
            btn_container,
            text="Exit",
            font=self.label_font,
            bg="#dc2626",
            fg="#ffffff",
            width=10,
            command=self.exit_app,
        ).pack(side="left", padx=(5, 0))

    def create_status_frame(self):
        self.status_frame = tk.Frame(self.root, bg="#e2e8f0", padx=14, pady=6)
        self.status_frame.pack(fill="x", side="bottom")

        self.status_var = tk.StringVar(value="Status: Ready")
        self.status_label = tk.Label(
            self.status_frame,
            textvariable=self.status_var,
            font=self.status_font,
            bg="#e2e8f0",
            fg="#1e293b",
            anchor="w",
        )
        self.status_label.pack(fill="x")

    def set_status(self, message, is_error=False):
        self.status_var.set(f"Status: {message}")
        self.status_label.config(fg="#b91c1c" if is_error else "#15803d")

    def validate_inputs(self):
        data = {key: widget.get().strip() for key, widget in self.entries.items()}
        data["address"] = self.address_text.get("1.0", "end-1c").strip()

        required_labels = {
            "emp_id": "Employee ID",
            "name": "Full Name",
            "email": "Email",
            "phone": "Phone",
            "position": "Position",
            "address": "Address",
        }

        for key, label in required_labels.items():
            if not data[key]:
                return None, f"{label} is required."

        if "@" not in data["email"] or "." not in data["email"].split("@")[-1]:
            return None, "Please enter a valid email address."

        if not any(ch.isdigit() for ch in data["phone"]):
            return None, "Phone number must contain digits."

        return data, None

    def append_to_csv(self, record):
        file_exists = os.path.exists(self.csv_file)
        fieldnames = ["emp_id", "name", "email", "phone", "position", "address"]
        with open(self.csv_file, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            if not file_exists:
                writer.writeheader()
            writer.writerow(record)

    def save_employee(self):
        record, error = self.validate_inputs()
        if error:
            self.set_status(error, is_error=True)
            messagebox.showwarning("Validation Error", error)
            return

        self.append_to_csv(record)
        self.set_status(f"Saved employee {record['emp_id']} ({record['name']}) to {self.csv_file}.")
        messagebox.showinfo("Success", f"Employee {record['name']} registered successfully.")

    def clear_form(self):
        for widget in self.entries.values():
            widget.delete(0, tk.END)
        self.address_text.delete("1.0", tk.END)
        self.entries["emp_id"].focus_set()
        self.status_var.set("Status: Form cleared")
        self.status_label.config(fg="#1e293b")

    def exit_app(self):
        if messagebox.askyesno("Confirm Exit", "Are you sure you want to exit?"):
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = EmployeeRegistrationApp(root)
    root.mainloop()
