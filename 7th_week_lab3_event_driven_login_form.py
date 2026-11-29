import tkinter as tk


class EventDrivenLoginForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Event-Driven Login Form")
        self.root.geometry("420x310")
        self.root.resizable(False, False)

        header = tk.Frame(self.root, bg="#1f618d", pady=12)
        header.pack(fill="x")
        tk.Label(
            header,
            text="User Login",
            font=("Segoe UI", 14, "bold"),
            bg="#1f618d",
            fg="white",
        ).pack()

        form_frame = tk.Frame(self.root, padx=25, pady=20)
        form_frame.pack(fill="both", expand=True)
        form_frame.columnconfigure(1, weight=1)

        tk.Label(form_frame, text="Username:", font=("Segoe UI", 10, "bold")).grid(
            row=0, column=0, sticky="e", padx=(0, 10), pady=8
        )
        self.username_entry = tk.Entry(form_frame, font=("Segoe UI", 11), highlightthickness=2)
        self.username_entry.grid(row=0, column=1, sticky="ew", pady=8)

        tk.Label(form_frame, text="Password:", font=("Segoe UI", 10, "bold")).grid(
            row=1, column=0, sticky="e", padx=(0, 10), pady=8
        )
        self.password_entry = tk.Entry(
            form_frame, font=("Segoe UI", 11), show="*", highlightthickness=2
        )
        self.password_entry.grid(row=1, column=1, sticky="ew", pady=8)

        self.focus_label = tk.Label(
            form_frame,
            text="Active Field: None",
            font=("Segoe UI", 9, "italic"),
            fg="#566573",
        )
        self.focus_label.grid(row=2, column=0, columnspan=2, pady=(4, 10))

        btn_frame = tk.Frame(form_frame)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=5)

        self.login_btn = tk.Button(
            btn_frame,
            text="Login",
            font=("Segoe UI", 10, "bold"),
            bg="#2874a6",
            fg="white",
            width=11,
            command=self.handle_login,
        )
        self.login_btn.pack(side="left", padx=6)

        self.clear_btn = tk.Button(
            btn_frame,
            text="Clear (Esc)",
            font=("Segoe UI", 10),
            width=11,
            command=self.clear_form,
        )
        self.clear_btn.pack(side="left", padx=6)

        self.status_label = tk.Label(
            self.root,
            text="Press Enter to Login or Esc to Clear",
            font=("Segoe UI", 10),
            bg="#ecf0f1",
            fg="#2c3e50",
            anchor="w",
            padx=12,
            pady=8,
        )
        self.status_label.pack(fill="x", side="bottom")

        self.username_entry.bind("<FocusIn>", lambda e: self.on_focus_in(self.username_entry, "Username"))
        self.username_entry.bind("<FocusOut>", lambda e: self.on_focus_out(self.username_entry))
        self.password_entry.bind("<FocusIn>", lambda e: self.on_focus_in(self.password_entry, "Password"))
        self.password_entry.bind("<FocusOut>", lambda e: self.on_focus_out(self.password_entry))

        self.username_entry.bind("<Return>", self.handle_login)
        self.password_entry.bind("<Return>", self.handle_login)
        self.root.bind("<Escape>", self.clear_form)

        self.username_entry.focus_set()

    def on_focus_in(self, widget, field_name):
        widget.config(highlightbackground="#2874a6", highlightcolor="#2874a6", bg="#ebf5fb")
        self.focus_label.config(text=f"Active Field: {field_name}", fg="#1f618d")

    def on_focus_out(self, widget):
        widget.config(highlightbackground="#d5dbdb", highlightcolor="#d5dbdb", bg="white")
        self.focus_label.config(text="Active Field: None", fg="#566573")

    def validate_inputs(self, username, password):
        if not username and not password:
            return False, "Error: Username and Password are required."
        if not username:
            return False, "Error: Username cannot be empty."
        if not password:
            return False, "Error: Password cannot be empty."
        if len(password) < 4:
            return False, "Error: Password must be at least 4 characters."
        return True, f"Success: Welcome, {username}!"

    def handle_login(self, event=None):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        is_valid, message = self.validate_inputs(username, password)

        if is_valid:
            self.status_label.config(text=message, fg="#1e8449", bg="#d4efdf")
        else:
            self.status_label.config(text=message, fg="#922b21", bg="#fadbd8")

    def clear_form(self, event=None):
        self.username_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.status_label.config(
            text="Form cleared. Ready for input.",
            fg="#2c3e50",
            bg="#ecf0f1",
        )
        self.username_entry.focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    app = EventDrivenLoginForm(root)
    root.mainloop()
