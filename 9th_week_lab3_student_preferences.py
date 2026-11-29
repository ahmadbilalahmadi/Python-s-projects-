import tkinter as tk
from tkinter import ttk, messagebox


class StudentPreferencesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Practical Lab 3 - Student Preferences Form")
        self.root.geometry("600x660")
        self.root.minsize(540, 600)

        self.name_var = tk.StringVar()
        self.dept_var = tk.StringVar(value="Software Engineering")
        self.mode_var = tk.StringVar(value="On-Campus")
        self.comm_email_var = tk.BooleanVar(value=True)
        self.comm_sms_var = tk.BooleanVar(value=False)
        self.comm_portal_var = tk.BooleanVar(value=True)
        self.exp_var = tk.IntVar(value=3)

        self.skills = [
            "Python",
            "Java",
            "C++",
            "JavaScript",
            "SQL & Databases",
            "Tkinter / GUI",
            "Git & GitHub",
            "Data Structures",
        ]

        self._build_ui()

    def _build_ui(self):
        header = tk.Frame(self.root, bg="#2c3e50", pady=10)
        header.pack(fill="x")
        tk.Label(
            header,
            text="Student Academic & Technical Preferences",
            bg="#2c3e50",
            fg="white",
            font=("Segoe UI", 13, "bold"),
        ).pack()

        container = tk.Frame(self.root, padx=18, pady=10)
        container.pack(fill="both", expand=True)

        info_lf = tk.LabelFrame(
            container, text="Basic Information", font=("Segoe UI", 10, "bold"), padx=12, pady=8
        )
        info_lf.pack(fill="x", pady=5)
        info_lf.columnconfigure(1, weight=1)

        tk.Label(info_lf, text="Student Name:").grid(
            row=0, column=0, sticky="w", padx=(0, 10), pady=4
        )
        self.name_entry = tk.Entry(info_lf, textvariable=self.name_var)
        self.name_entry.grid(row=0, column=1, sticky="ew", pady=4)

        tk.Label(info_lf, text="Department:").grid(
            row=1, column=0, sticky="w", padx=(0, 10), pady=4
        )
        dept_combo = ttk.Combobox(
            info_lf,
            textvariable=self.dept_var,
            values=(
                "Software Engineering",
                "Computer Science",
                "Information Technology",
                "Information Systems",
            ),
            state="readonly",
        )
        dept_combo.grid(row=1, column=1, sticky="ew", pady=4)

        study_lf = tk.LabelFrame(
            container,
            text="Study Mode & Communication",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=8,
        )
        study_lf.pack(fill="x", pady=5)

        mode_row = tk.Frame(study_lf)
        mode_row.pack(fill="x", pady=2)
        tk.Label(mode_row, text="Study Mode:", width=16, anchor="w").pack(side="left")
        for mode in ("On-Campus", "Online", "Hybrid"):
            tk.Radiobutton(
                mode_row, text=mode, value=mode, variable=self.mode_var
            ).pack(side="left", padx=8)

        comm_row = tk.Frame(study_lf)
        comm_row.pack(fill="x", pady=2)
        tk.Label(comm_row, text="Communication:", width=16, anchor="w").pack(side="left")
        tk.Checkbutton(comm_row, text="Email", variable=self.comm_email_var).pack(
            side="left", padx=8
        )
        tk.Checkbutton(comm_row, text="SMS", variable=self.comm_sms_var).pack(
            side="left", padx=8
        )
        tk.Checkbutton(comm_row, text="Portal Alerts", variable=self.comm_portal_var).pack(
            side="left", padx=8
        )

        tech_lf = tk.LabelFrame(
            container,
            text="Technical Background",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=8,
        )
        tech_lf.pack(fill="both", expand=True, pady=5)
        tech_lf.columnconfigure(1, weight=1)
        tech_lf.rowconfigure(1, weight=1)

        tk.Label(tech_lf, text="Experience (1-10):").grid(
            row=0, column=0, sticky="w", padx=(0, 10), pady=4
        )
        exp_scale = tk.Scale(
            tech_lf, from_=1, to=10, orient="horizontal", variable=self.exp_var
        )
        exp_scale.grid(row=0, column=1, sticky="ew", pady=4)

        tk.Label(tech_lf, text="Skills (Multi-Select):").grid(
            row=1, column=0, sticky="nw", padx=(0, 10), pady=4
        )
        list_wrap = tk.Frame(tech_lf)
        list_wrap.grid(row=1, column=1, sticky="nsew", pady=4)
        list_wrap.rowconfigure(0, weight=1)
        list_wrap.columnconfigure(0, weight=1)

        self.skills_listbox = tk.Listbox(
            list_wrap, selectmode=tk.MULTIPLE, height=5, exportselection=False
        )
        self.skills_listbox.grid(row=0, column=0, sticky="nsew")
        sb = tk.Scrollbar(list_wrap, orient="vertical", command=self.skills_listbox.yview)
        sb.grid(row=0, column=1, sticky="ns")
        self.skills_listbox.config(yscrollcommand=sb.set)

        for skill in self.skills:
            self.skills_listbox.insert(tk.END, skill)

        btn_row = tk.Frame(container)
        btn_row.pack(pady=8)
        tk.Button(
            btn_row,
            text="Submit & Validate",
            width=16,
            bg="#27ae60",
            fg="white",
            command=self.submit_form,
        ).pack(side="left", padx=8)
        tk.Button(
            btn_row,
            text="Clear",
            width=12,
            bg="#95a5a6",
            fg="white",
            command=self.clear_form,
        ).pack(side="left", padx=8)

        summary_lf = tk.LabelFrame(
            container,
            text="Structured Summary",
            font=("Segoe UI", 10, "bold"),
            padx=10,
            pady=6,
        )
        summary_lf.pack(fill="x", pady=4)

        self.summary_text = tk.Text(
            summary_lf, height=7, state="disabled", bg="#f8f9fa", padx=8, pady=6
        )
        self.summary_text.pack(fill="x")

    def submit_form(self):
        name = self.name_var.get().strip()
        if not name:
            messagebox.showerror("Validation Error", "Student Name is required.")
            self.name_entry.focus_set()
            return

        selected_indices = self.skills_listbox.curselection()
        if not selected_indices:
            messagebox.showerror("Validation Error", "Please select at least one skill.")
            return

        comms = []
        if self.comm_email_var.get():
            comms.append("Email")
        if self.comm_sms_var.get():
            comms.append("SMS")
        if self.comm_portal_var.get():
            comms.append("Portal Alerts")

        if not comms:
            messagebox.showerror(
                "Validation Error", "Select at least one communication preference."
            )
            return

        skills_chosen = ", ".join(self.skills_listbox.get(i) for i in selected_indices)
        summary = (
            f"Student Name   : {name}\n"
            f"Department     : {self.dept_var.get()}\n"
            f"Study Mode     : {self.mode_var.get()}\n"
            f"Communication  : {', '.join(comms)}\n"
            f"Experience Lvl : {self.exp_var.get()} / 10\n"
            f"Selected Skills: {skills_chosen}"
        )

        self.summary_text.config(state="normal")
        self.summary_text.delete("1.0", tk.END)
        self.summary_text.insert("1.0", summary)
        self.summary_text.config(state="disabled")

    def clear_form(self):
        self.name_var.set("")
        self.dept_var.set("Software Engineering")
        self.mode_var.set("On-Campus")
        self.comm_email_var.set(True)
        self.comm_sms_var.set(False)
        self.comm_portal_var.set(True)
        self.exp_var.set(3)
        self.skills_listbox.selection_clear(0, tk.END)
        self.summary_text.config(state="normal")
        self.summary_text.delete("1.0", tk.END)
        self.summary_text.config(state="disabled")
        self.name_entry.focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    StudentPreferencesApp(root)
    root.mainloop()
