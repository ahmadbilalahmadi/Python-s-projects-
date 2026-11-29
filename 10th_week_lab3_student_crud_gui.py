import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

class StudentCRUDApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student CRUD Manager (SQLite)")
        self.root.geometry("760x480")
        self.root.minsize(680, 420)

        self.db_name = "students_crud.db"
        self.selected_record_id = None
        self._init_db()

        self.name_var = tk.StringVar()
        self.email_var = tk.StringVar()
        self.dept_var = tk.StringVar(value="Computer Science")
        self.semester_var = tk.StringVar()
        self.search_var = tk.StringVar()

        self._build_ui()
        self.load_records()

    def _init_db(self):
        with sqlite3.connect(self.db_name) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    department TEXT NOT NULL,
                    semester INTEGER NOT NULL
                )
            """)

    def _build_ui(self):
        header = tk.Frame(self.root, bg="#1e3a5f", pady=10)
        header.pack(fill="x")
        tk.Label(
            header,
            text="Student Database Management (CRUD)",
            bg="#1e3a5f",
            fg="white",
            font=("Segoe UI", 14, "bold")
        ).pack()

        main_frame = tk.Frame(self.root, padx=15, pady=12)
        main_frame.pack(fill="both", expand=True)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(0, weight=1)

        form_frame = tk.LabelFrame(main_frame, text="Student Details", padx=12, pady=12)
        form_frame.grid(row=0, column=0, sticky="ns", padx=(0, 12))

        tk.Label(form_frame, text="Full Name:").grid(row=0, column=0, sticky="w", pady=5)
        self.name_entry = tk.Entry(form_frame, textvariable=self.name_var, width=26)
        self.name_entry.grid(row=1, column=0, sticky="ew", pady=(0, 8))

        tk.Label(form_frame, text="Email:").grid(row=2, column=0, sticky="w", pady=5)
        tk.Entry(form_frame, textvariable=self.email_var, width=26).grid(row=3, column=0, sticky="ew", pady=(0, 8))

        tk.Label(form_frame, text="Department:").grid(row=4, column=0, sticky="w", pady=5)
        dept_combo = ttk.Combobox(
            form_frame,
            textvariable=self.dept_var,
            values=["Computer Science", "Software Engineering", "Information Technology", "Data Science"],
            state="readonly",
            width=24
        )
        dept_combo.grid(row=5, column=0, sticky="ew", pady=(0, 8))

        tk.Label(form_frame, text="Semester (1-8):").grid(row=6, column=0, sticky="w", pady=5)
        tk.Entry(form_frame, textvariable=self.semester_var, width=26).grid(row=7, column=0, sticky="ew", pady=(0, 12))

        btn_grid = tk.Frame(form_frame)
        btn_grid.grid(row=8, column=0, sticky="ew", pady=(5, 0))
        btn_grid.columnconfigure((0, 1), weight=1)

        tk.Button(btn_grid, text="Add Student", bg="#2e7d32", fg="white", command=self.add_student).grid(
            row=0, column=0, sticky="ew", padx=(0, 4), pady=3
        )
        tk.Button(btn_grid, text="Update", bg="#1565c0", fg="white", command=self.update_student).grid(
            row=0, column=1, sticky="ew", padx=(4, 0), pady=3
        )
        tk.Button(btn_grid, text="Delete", bg="#c62828", fg="white", command=self.delete_student).grid(
            row=1, column=0, sticky="ew", padx=(0, 4), pady=3
        )
        tk.Button(btn_grid, text="Clear Form", command=self.clear_form).grid(
            row=1, column=1, sticky="ew", padx=(4, 0), pady=3
        )

        list_frame = tk.LabelFrame(main_frame, text="Stored Records", padx=10, pady=10)
        list_frame.grid(row=0, column=1, sticky="nsew")
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(1, weight=1)

        search_bar = tk.Frame(list_frame)
        search_bar.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 8))
        search_bar.columnconfigure(1, weight=1)

        tk.Label(search_bar, text="Search Name:").grid(row=0, column=0, padx=(0, 6))
        search_entry = tk.Entry(search_bar, textvariable=self.search_var)
        search_entry.grid(row=0, column=1, sticky="ew", padx=(0, 6))
        search_entry.bind("<KeyRelease>", lambda e: self.search_students())
        tk.Button(search_bar, text="Show All", command=self.reset_search).grid(row=0, column=2)

        columns = ("id", "name", "email", "department", "semester")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", selectmode="browse")
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Name")
        self.tree.heading("email", text="Email")
        self.tree.heading("department", text="Department")
        self.tree.heading("semester", text="Sem")

        self.tree.column("id", width=40, anchor="center")
        self.tree.column("name", width=130)
        self.tree.column("email", width=160)
        self.tree.column("department", width=130)
        self.tree.column("semester", width=45, anchor="center")

        self.tree.grid(row=1, column=0, sticky="nsew")
        self.tree.bind("<<TreeviewSelect>>", self.on_record_select)

        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree.yview)
        scrollbar.grid(row=1, column=1, sticky="ns")
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.status_var = tk.StringVar(value="Ready.")
        tk.Label(self.root, textvariable=self.status_var, anchor="w", padx=15, pady=5, bg="#eceff1").pack(fill="x")

    def _validate_inputs(self):
        name = self.name_var.get().strip()
        email = self.email_var.get().strip()
        dept = self.dept_var.get().strip()
        sem_text = self.semester_var.get().strip()

        if not name or not email or not dept or not sem_text:
            messagebox.showwarning("Validation Error", "All fields are required.")
            return None

        if "@" not in email or "." not in email.split("@")[-1]:
            messagebox.showwarning("Validation Error", "Please enter a valid email address.")
            return None

        try:
            semester = int(sem_text)
            if not (1 <= semester <= 12):
                raise ValueError
        except ValueError:
            messagebox.showwarning("Validation Error", "Semester must be a valid number between 1 and 12.")
            return None

        return name, email, dept, semester

    def load_records(self, query_filter=""):
        for item in self.tree.get_children():
            self.tree.delete(item)

        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            if query_filter:
                cursor.execute(
                    "SELECT id, name, email, department, semester FROM students WHERE name LIKE ? ORDER BY id",
                    (f"%{query_filter}%",)
                )
            else:
                cursor.execute("SELECT id, name, email, department, semester FROM students ORDER BY id")

            for row in cursor.fetchall():
                self.tree.insert("", tk.END, values=row)

    def add_student(self):
        validated = self._validate_inputs()
        if not validated:
            return

        name, email, dept, semester = validated
        try:
            with sqlite3.connect(self.db_name) as conn:
                conn.execute(
                    "INSERT INTO students (name, email, department, semester) VALUES (?, ?, ?, ?)",
                    (name, email, dept, semester)
                )
            self.clear_form()
            self.load_records(self.search_var.get().strip())
            self.status_var.set(f"Added student '{name}'.")
        except sqlite3.IntegrityError:
            messagebox.showerror("Duplicate Email", f"The email '{email}' is already registered.")

    def on_record_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return

        values = self.tree.item(selected[0], "values")
        self.selected_record_id = int(values[0])
        self.name_var.set(values[1])
        self.email_var.set(values[2])
        self.dept_var.set(values[3])
        self.semester_var.set(str(values[4]))
        self.status_var.set(f"Selected record ID {self.selected_record_id}.")

    def update_student(self):
        if self.selected_record_id is None:
            messagebox.showinfo("No Selection", "Select a student record from the table to update.")
            return

        validated = self._validate_inputs()
        if not validated:
            return

        name, email, dept, semester = validated
        try:
            with sqlite3.connect(self.db_name) as conn:
                conn.execute(
                    "UPDATE students SET name = ?, email = ?, department = ?, semester = ? WHERE id = ?",
                    (name, email, dept, semester, self.selected_record_id)
                )
            self.load_records(self.search_var.get().strip())
            self.status_var.set(f"Updated record ID {self.selected_record_id}.")
        except sqlite3.IntegrityError:
            messagebox.showerror("Duplicate Email", f"Another student already uses '{email}'.")

    def delete_student(self):
        if self.selected_record_id is None:
            messagebox.showinfo("No Selection", "Select a student record from the table to delete.")
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete student ID {self.selected_record_id}?"
        )
        if not confirm:
            return

        with sqlite3.connect(self.db_name) as conn:
            conn.execute("DELETE FROM students WHERE id = ?", (self.selected_record_id,))

        deleted_id = self.selected_record_id
        self.clear_form()
        self.load_records(self.search_var.get().strip())
        self.status_var.set(f"Deleted record ID {deleted_id}.")

    def search_students(self):
        self.load_records(self.search_var.get().strip())

    def reset_search(self):
        self.search_var.set("")
        self.load_records()
        self.status_var.set("Showing all records.")

    def clear_form(self):
        self.selected_record_id = None
        self.name_var.set("")
        self.email_var.set("")
        self.dept_var.set("Computer Science")
        self.semester_var.set("")
        for item in self.tree.selection():
            self.tree.selection_remove(item)
        self.name_entry.focus_set()
        self.status_var.set("Form cleared.")

if __name__ == "__main__":
    root = tk.Tk()
    app = StudentCRUDApp(root)
    root.mainloop()
