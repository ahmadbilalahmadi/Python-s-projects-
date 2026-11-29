import tkinter as tk
from tkinter import messagebox


class EventDrivenRegistrationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Event-Driven Student Registration")
        self.root.geometry("540x480")
        self.root.minsize(480, 440)
        self.status_reset_id = None

        self.root.protocol("WM_DELETE_WINDOW", self.handle_exit)

        self.build_ui()
        self.bind_events()

    def build_ui(self):
        header_frame = tk.Frame(self.root, bg="#1e3a5f", pady=14)
        header_frame.pack(fill="x")

        tk.Label(
            header_frame,
            text="Student Registration System",
            font=("Segoe UI", 15, "bold"),
            bg="#1e3a5f",
            fg="white"
        ).pack()

        tk.Label(
            header_frame,
            text="Shortcuts: Enter = Save | Ctrl+S = Quick Save | Esc = Clear",
            font=("Segoe UI", 9, "italic"),
            bg="#1e3a5f",
            fg="#cbd5e1"
        ).pack(pady=(2, 0))

        form_frame = tk.Frame(self.root, padx=24, pady=16)
        form_frame.pack(fill="both", expand=True)
        form_frame.columnconfigure(1, weight=1)
        form_frame.rowconfigure(4, weight=1)

        self.fields = {}
        labels = [
            ("student_id", "Student ID:"),
            ("full_name", "Full Name:"),
            ("email", "Email Address:"),
            ("department", "Department:")
        ]

        for row_idx, (key, text) in enumerate(labels):
            tk.Label(
                form_frame,
                text=text,
                font=("Segoe UI", 10, "bold")
            ).grid(row=row_idx, column=0, sticky="e", padx=(0, 12), pady=7)

            entry = tk.Entry(
                form_frame,
                font=("Segoe UI", 10),
                relief="solid",
                bd=1,
                bg="#ffffff"
            )
            entry.grid(row=row_idx, column=1, sticky="ew", pady=7, ipady=3)
            self.fields[key] = entry

        tk.Label(
            form_frame,
            text="Notes / Address:",
            font=("Segoe UI", 10, "bold")
        ).grid(row=4, column=0, sticky="ne", padx=(0, 12), pady=7)

        text_container = tk.Frame(form_frame, relief="solid", bd=1)
        text_container.grid(row=4, column=1, sticky="nsew", pady=7)
        text_container.columnconfigure(0, weight=1)
        text_container.rowconfigure(0, weight=1)

        self.notes_text = tk.Text(
            text_container,
            height=4,
            font=("Segoe UI", 10),
            relief="flat",
            bg="#ffffff",
            wrap="word"
        )
        self.notes_text.grid(row=0, column=0, sticky="nsew")

        scrollbar = tk.Scrollbar(text_container, command=self.notes_text.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.notes_text.config(yscrollcommand=scrollbar.set)

        actions_frame = tk.Frame(self.root, pady=10)
        actions_frame.pack(fill="x")

        btn_box = tk.Frame(actions_frame)
        btn_box.pack()

        self.save_btn = tk.Button(
            btn_box,
            text="Save Registration",
            font=("Segoe UI", 10, "bold"),
            bg="#16a34a",
            fg="white",
            activebackground="#15803d",
            activeforeground="white",
            width=16,
            cursor="hand2",
            command=self.handle_save
        )
        self.save_btn.pack(side="left", padx=6)

        self.clear_btn = tk.Button(
            btn_box,
            text="Clear",
            font=("Segoe UI", 10),
            bg="#e2e8f0",
            fg="#1e293b",
            width=10,
            cursor="hand2",
            command=self.handle_clear
        )
        self.clear_btn.pack(side="left", padx=6)

        self.exit_btn = tk.Button(
            btn_box,
            text="Exit",
            font=("Segoe UI", 10),
            bg="#dc2626",
            fg="white",
            activebackground="#b91c1c",
            activeforeground="white",
            width=10,
            cursor="hand2",
            command=self.handle_exit
        )
        self.exit_btn.pack(side="left", padx=6)

        status_frame = tk.Frame(self.root, bg="#f1f5f9", height=32)
        status_frame.pack(fill="x", side="bottom")

        self.status_label = tk.Label(
            status_frame,
            text="Ready — Fill out the form and press Save or Enter.",
            font=("Segoe UI", 9),
            bg="#f1f5f9",
            fg="#334155",
            anchor="w",
            padx=12,
            pady=6
        )
        self.status_label.pack(fill="x")

        self.fields["student_id"].focus_set()

    def bind_events(self):
        self.root.bind("<Return>", self.on_enter_pressed)
        self.root.bind("<Escape>", self.handle_clear)
        self.root.bind("<Control-s>", self.handle_save)
        self.root.bind("<Control-S>", self.handle_save)

        for name, entry in self.fields.items():
            entry.bind("<FocusIn>", lambda e, w=entry, n=name: self.on_focus_in(w, n))
            entry.bind("<FocusOut>", lambda e, w=entry: self.on_focus_out(w))

        self.notes_text.bind("<FocusIn>", lambda e: self.on_focus_in(self.notes_text, "notes_text"))
        self.notes_text.bind("<FocusOut>", lambda e: self.on_focus_out(self.notes_text))

        self.save_btn.bind("<Enter>", self.on_save_hover_enter)
        self.save_btn.bind("<Leave>", self.on_save_hover_leave)

    def on_focus_in(self, widget, field_name):
        widget.config(bg="#eff6ff")
        readable = field_name.replace("_", " ").title()
        self.set_temporary_status(f"Editing: {readable}", "#1d4ed8", reset=False)

    def on_focus_out(self, widget):
        widget.config(bg="#ffffff")

    def on_save_hover_enter(self, event=None):
        self.save_btn.config(bg="#15803d")
        self.set_temporary_status("Click or press Enter to validate and save record.", "#0f766e", reset=False)

    def on_save_hover_leave(self, event=None):
        self.save_btn.config(bg="#16a34a")
        self.reset_status()

    def on_enter_pressed(self, event=None):
        if self.root.focus_get() == self.notes_text:
            return
        self.handle_save()
        return "break"

    def set_temporary_status(self, message, color="#334155", reset=True, delay=3500):
        if self.status_reset_id is not None:
            self.root.after_cancel(self.status_reset_id)
            self.status_reset_id = None

        self.status_label.config(text=message, fg=color)

        if reset:
            self.status_reset_id = self.root.after(delay, self.reset_status)

    def reset_status(self):
        self.status_reset_id = None
        self.status_label.config(
            text="Ready — Fill out the form and press Save or Enter.",
            fg="#334155"
        )

    def validate_inputs(self):
        sid = self.fields["student_id"].get().strip()
        name = self.fields["full_name"].get().strip()
        email = self.fields["email"].get().strip()
        dept = self.fields["department"].get().strip()
        notes = self.notes_text.get("1.0", tk.END).strip()

        if not sid or not name or not email or not dept:
            return None, "Error: Student ID, Full Name, Email, and Department are required."
        if "@" not in email or "." not in email:
            return None, "Error: Please enter a valid email address."

        return {
            "Student ID": sid,
            "Full Name": name,
            "Email": email,
            "Department": dept,
            "Notes": notes if notes else "N/A"
        }, None

    def handle_save(self, event=None):
        data, error = self.validate_inputs()
        if error:
            self.set_temporary_status(error, "#dc2626", reset=True)
            return "break"

        print("=== Registered Student ===")
        for key, value in data.items():
            print(f"{key}: {value}")
        print("==========================\n")

        self.set_temporary_status(
            f"Saved registration for {data['Full Name']} ({data['Student ID']})!",
            "#15803d",
            reset=True
        )
        return "break"

    def handle_clear(self, event=None):
        for entry in self.fields.values():
            entry.delete(0, tk.END)
        self.notes_text.delete("1.0", tk.END)
        self.fields["student_id"].focus_set()
        self.set_temporary_status("All form fields cleared.", "#b45309", reset=True)
        return "break"

    def handle_exit(self):
        if messagebox.askyesno("Confirm Exit", "Are you sure you want to exit the application?"):
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = EventDrivenRegistrationApp(root)
    root.mainloop()
