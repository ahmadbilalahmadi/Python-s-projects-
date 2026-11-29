import tkinter as tk
from tkinter import messagebox


class PersonalInformationForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Information Form")
        self.root.geometry("450x380")
        self.root.minsize(380, 340)

        self.create_header()
        self.create_form()
        self.create_footer()

    def create_header(self):
        self.header_frame = tk.Frame(self.root, bg="#2c3e50", pady=12)
        self.header_frame.pack(fill="x")

        title_label = tk.Label(
            self.header_frame,
            text="Personal Information Form",
            bg="#2c3e50",
            fg="white",
            font=("Arial", 14, "bold")
        )
        title_label.pack()

    def create_form(self):
        self.form_frame = tk.Frame(self.root, padx=20, pady=15)
        self.form_frame.pack(fill="both", expand=True)

        self.form_frame.columnconfigure(1, weight=1)

        fields = [
            ("Full Name:", "full_name_entry"),
            ("Student ID:", "student_id_entry"),
            ("Email:", "email_entry"),
            ("Department:", "department_entry"),
            ("Semester:", "semester_entry"),
            ("Phone:", "phone_entry")
        ]

        self.entries = {}

        for row_index, (label_text, attr_name) in enumerate(fields):
            label = tk.Label(self.form_frame, text=label_text, anchor="e")
            label.grid(row=row_index, column=0, sticky="e", padx=(0, 10), pady=6)

            entry = tk.Entry(self.form_frame)
            entry.grid(row=row_index, column=1, sticky="ew", pady=6)

            setattr(self, attr_name, entry)
            self.entries[label_text[:-1]] = entry

    def create_footer(self):
        self.footer_frame = tk.Frame(self.root, bg="#ecf0f1", pady=10)
        self.footer_frame.pack(fill="x", side="bottom")

        button_container = tk.Frame(self.footer_frame, bg="#ecf0f1")
        button_container.pack()

        save_button = tk.Button(
            button_container,
            text="Save",
            width=10,
            command=self.save_information
        )
        save_button.pack(side="left", padx=6)

        clear_button = tk.Button(
            button_container,
            text="Clear",
            width=10,
            command=self.clear_form
        )
        clear_button.pack(side="left", padx=6)

        exit_button = tk.Button(
            button_container,
            text="Exit",
            width=10,
            command=self.exit_application
        )
        exit_button.pack(side="left", padx=6)

    def save_information(self):
        data = {field: entry.get().strip() for field, entry in self.entries.items()}

        print("--- Personal Information ---")
        for field, value in data.items():
            print(f"{field:<12}: {value}")
        print("----------------------------\n")

        summary = "\n".join(f"{field}: {value}" for field, value in data.items())
        messagebox.showinfo("Saved Information", summary)

    def clear_form(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        self.full_name_entry.focus_set()

    def exit_application(self):
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = PersonalInformationForm(root)
    root.mainloop()
