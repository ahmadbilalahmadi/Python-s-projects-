import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox


class ContactDatabase:
    def __init__(self, db_name="contacts.db"):
        self.db_name = db_name
        self.create_table()

    def _connect(self):
        return sqlite3.connect(self.db_name)

    def create_table(self):
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS contacts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    phone TEXT NOT NULL UNIQUE,
                    email TEXT NOT NULL UNIQUE,
                    category TEXT NOT NULL
                )
                """
            )

    def add_contact(self, name, phone, email, category):
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO contacts (name, phone, email, category)
                VALUES (?, ?, ?, ?)
                """,
                (name, phone, email, category),
            )

    def get_all_contacts(self):
        with self._connect() as conn:
            cursor = conn.execute(
                "SELECT id, name, phone, email, category FROM contacts ORDER BY id ASC"
            )
            return cursor.fetchall()

    def search_contacts(self, keyword):
        pattern = f"%{keyword}%"
        with self._connect() as conn:
            cursor = conn.execute(
                """
                SELECT id, name, phone, email, category
                FROM contacts
                WHERE name LIKE ? OR phone LIKE ? OR email LIKE ? OR category LIKE ?
                ORDER BY id ASC
                """,
                (pattern, pattern, pattern, pattern),
            )
            return cursor.fetchall()

    def update_contact(self, contact_id, name, phone, email, category):
        with self._connect() as conn:
            conn.execute(
                """
                UPDATE contacts
                SET name = ?, phone = ?, email = ?, category = ?
                WHERE id = ?
                """,
                (name, phone, email, category, contact_id),
            )

    def delete_contact(self, contact_id):
        with self._connect() as conn:
            conn.execute("DELETE FROM contacts WHERE id = ?", (contact_id,))


class ContactManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Contact Management System")
        self.root.geometry("820x520")
        self.root.minsize(720, 460)

        self.db = ContactDatabase("contacts.db")
        self.selected_id = None

        self.name_var = tk.StringVar()
        self.phone_var = tk.StringVar()
        self.email_var = tk.StringVar()
        self.category_var = tk.StringVar(value="Personal")
        self.search_var = tk.StringVar()

        self._build_ui()
        self.load_contacts()

    def _build_ui(self):
        header_frame = tk.Frame(self.root, bg="#1e3a5f", pady=12)
        header_frame.pack(fill="x")
        tk.Label(
            header_frame,
            text="Contact Management Application",
            font=("Segoe UI", 15, "bold"),
            bg="#1e3a5f",
            fg="white",
        ).pack()

        main_frame = tk.Frame(self.root, padx=14, pady=12)
        main_frame.pack(fill="both", expand=True)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(0, weight=1)

        form_frame = tk.LabelFrame(
            main_frame, text="Contact Details", font=("Segoe UI", 10, "bold"), padx=12, pady=12
        )
        form_frame.grid(row=0, column=0, sticky="ns", padx=(0, 12))

        tk.Label(form_frame, text="Full Name:*", font=("Segoe UI", 10)).grid(
            row=0, column=0, sticky="w", pady=(0, 2)
        )
        self.name_entry = tk.Entry(form_frame, textvariable=self.name_var, width=28, font=("Segoe UI", 10))
        self.name_entry.grid(row=1, column=0, pady=(0, 10))

        tk.Label(form_frame, text="Phone Number:*", font=("Segoe UI", 10)).grid(
            row=2, column=0, sticky="w", pady=(0, 2)
        )
        self.phone_entry = tk.Entry(form_frame, textvariable=self.phone_var, width=28, font=("Segoe UI", 10))
        self.phone_entry.grid(row=3, column=0, pady=(0, 10))

        tk.Label(form_frame, text="Email Address:*", font=("Segoe UI", 10)).grid(
            row=4, column=0, sticky="w", pady=(0, 2)
        )
        self.email_entry = tk.Entry(form_frame, textvariable=self.email_var, width=28, font=("Segoe UI", 10))
        self.email_entry.grid(row=5, column=0, pady=(0, 10))

        tk.Label(form_frame, text="Category:*", font=("Segoe UI", 10)).grid(
            row=6, column=0, sticky="w", pady=(0, 2)
        )
        self.category_combo = ttk.Combobox(
            form_frame,
            textvariable=self.category_var,
            values=("Personal", "Work", "Family", "Academic", "Other"),
            state="readonly",
            width=26,
            font=("Segoe UI", 10),
        )
        self.category_combo.grid(row=7, column=0, pady=(0, 14))

        btn_grid = tk.Frame(form_frame)
        btn_grid.grid(row=8, column=0, sticky="ew")
        btn_grid.columnconfigure(0, weight=1)
        btn_grid.columnconfigure(1, weight=1)

        tk.Button(
            btn_grid,
            text="Add",
            command=self.handle_add,
            bg="#2e7d32",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            pady=5,
        ).grid(row=0, column=0, sticky="ew", padx=(0, 4), pady=4)

        tk.Button(
            btn_grid,
            text="Update",
            command=self.handle_update,
            bg="#1565c0",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            pady=5,
        ).grid(row=0, column=1, sticky="ew", padx=(4, 0), pady=4)

        tk.Button(
            btn_grid,
            text="Delete",
            command=self.handle_delete,
            bg="#c62828",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            pady=5,
        ).grid(row=1, column=0, sticky="ew", padx=(0, 4), pady=4)

        tk.Button(
            btn_grid,
            text="Clear",
            command=self.clear_form,
            bg="#546e7a",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            pady=5,
        ).grid(row=1, column=1, sticky="ew", padx=(4, 0), pady=4)

        list_frame = tk.LabelFrame(
            main_frame, text="Stored Contacts", font=("Segoe UI", 10, "bold"), padx=10, pady=10
        )
        list_frame.grid(row=0, column=1, sticky="nsew")
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(1, weight=1)

        search_bar = tk.Frame(list_frame)
        search_bar.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 8))
        search_bar.columnconfigure(1, weight=1)

        tk.Label(search_bar, text="Search:", font=("Segoe UI", 10)).grid(row=0, column=0, padx=(0, 6))
        search_entry = tk.Entry(search_bar, textvariable=self.search_var, font=("Segoe UI", 10))
        search_entry.grid(row=0, column=1, sticky="ew", padx=(0, 6))
        search_entry.bind("<Return>", lambda event: self.handle_search())

        tk.Button(search_bar, text="Find", command=self.handle_search, width=8).grid(
            row=0, column=2, padx=(0, 4)
        )
        tk.Button(search_bar, text="Show All", command=self.handle_reset_search, width=8).grid(
            row=0, column=3
        )

        columns = ("id", "name", "phone", "email", "category")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", selectmode="browse")
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Name")
        self.tree.heading("phone", text="Phone")
        self.tree.heading("email", text="Email")
        self.tree.heading("category", text="Category")

        self.tree.column("id", width=40, anchor="center", stretch=False)
        self.tree.column("name", width=140, anchor="w")
        self.tree.column("phone", width=110, anchor="w")
        self.tree.column("email", width=165, anchor="w")
        self.tree.column("category", width=90, anchor="center")

        y_scroll = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=y_scroll.set)

        self.tree.grid(row=1, column=0, sticky="nsew")
        y_scroll.grid(row=1, column=1, sticky="ns")
        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)

        self.status_var = tk.StringVar(value="Ready.")
        status_bar = tk.Label(
            self.root,
            textvariable=self.status_var,
            anchor="w",
            bg="#eceff1",
            fg="#263238",
            padx=12,
            pady=5,
            font=("Segoe UI", 9),
        )
        status_bar.pack(fill="x", side="bottom")

    def _validate_inputs(self):
        name = self.name_var.get().strip()
        phone = self.phone_var.get().strip()
        email = self.email_var.get().strip()
        category = self.category_var.get().strip()

        if not name or not phone or not email or not category:
            messagebox.showwarning("Validation Error", "All fields marked with * are required.")
            return None
        if "@" not in email or "." not in email.split("@")[-1]:
            messagebox.showwarning("Validation Error", "Please enter a valid email address.")
            return None
        return name, phone, email, category

    def _populate_tree(self, rows):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for row in rows:
            self.tree.insert("", "end", values=row)

    def load_contacts(self):
        try:
            rows = self.db.get_all_contacts()
            self._populate_tree(rows)
            self.status_var.set(f"Loaded {len(rows)} contact(s).")
        except sqlite3.Error as exc:
            messagebox.showerror("Database Error", f"Failed to load contacts:\n{exc}")

    def handle_add(self):
        validated = self._validate_inputs()
        if not validated:
            return
        name, phone, email, category = validated
        try:
            self.db.add_contact(name, phone, email, category)
            self.load_contacts()
            self.clear_form()
            self.status_var.set(f"Added contact '{name}'.")
        except sqlite3.IntegrityError:
            messagebox.showerror(
                "Duplicate Entry",
                "A contact with this phone number or email address already exists.",
            )
        except sqlite3.Error as exc:
            messagebox.showerror("Database Error", f"Failed to add contact:\n{exc}")

    def on_tree_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        values = self.tree.item(selected[0], "values")
        self.selected_id = int(values[0])
        self.name_var.set(values[1])
        self.phone_var.set(values[2])
        self.email_var.set(values[3])
        self.category_var.set(values[4])
        self.status_var.set(f"Selected Contact ID: {self.selected_id}")

    def handle_update(self):
        if self.selected_id is None:
            messagebox.showinfo("No Selection", "Select a contact from the table to update.")
            return
        validated = self._validate_inputs()
        if not validated:
            return
        name, phone, email, category = validated
        try:
            self.db.update_contact(self.selected_id, name, phone, email, category)
            updated_id = self.selected_id
            self.load_contacts()
            self.clear_form()
            self.status_var.set(f"Updated contact ID {updated_id}.")
        except sqlite3.IntegrityError:
            messagebox.showerror(
                "Duplicate Entry",
                "Another contact already uses that phone number or email address.",
            )
        except sqlite3.Error as exc:
            messagebox.showerror("Database Error", f"Failed to update contact:\n{exc}")

    def handle_delete(self):
        if self.selected_id is None:
            messagebox.showinfo("No Selection", "Select a contact from the table to delete.")
            return
        contact_name = self.name_var.get().strip()
        confirm = messagebox.askyesno(
            "Confirm Deletion",
            f"Are you sure you want to delete '{contact_name}' (ID: {self.selected_id})?",
        )
        if not confirm:
            return
        try:
            deleted_id = self.selected_id
            self.db.delete_contact(deleted_id)
            self.load_contacts()
            self.clear_form()
            self.status_var.set(f"Deleted contact ID {deleted_id}.")
        except sqlite3.Error as exc:
            messagebox.showerror("Database Error", f"Failed to delete contact:\n{exc}")

    def handle_search(self):
        keyword = self.search_var.get().strip()
        try:
            if not keyword:
                self.load_contacts()
                return
            rows = self.db.search_contacts(keyword)
            self._populate_tree(rows)
            self.status_var.set(f"Found {len(rows)} matching contact(s) for '{keyword}'.")
        except sqlite3.Error as exc:
            messagebox.showerror("Database Error", f"Search failed:\n{exc}")

    def handle_reset_search(self):
        self.search_var.set("")
        self.load_contacts()

    def clear_form(self):
        self.selected_id = None
        self.name_var.set("")
        self.phone_var.set("")
        self.email_var.set("")
        self.category_var.set("Personal")
        for item in self.tree.selection():
            self.tree.selection_remove(item)
        self.name_entry.focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    app = ContactManagerApp(root)
    root.mainloop()
