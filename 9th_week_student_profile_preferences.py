import tkinter as tk
from tkinter import ttk, messagebox


class StudentProfilePreferencesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Student Profile & Preferences")
        self.root.geometry("760x640")
        self.root.minsize(680, 560)

        self.name_var = tk.StringVar()
        self.student_id_var = tk.StringVar()
        self.program_var = tk.StringVar()
        self.study_mode_var = tk.StringVar(value="")
        self.hours_var = tk.IntVar(value=15)

        self.chk_email = tk.BooleanVar(value=False)
        self.chk_sms = tk.BooleanVar(value=False)
        self.chk_portal = tk.BooleanVar(value=True)
        self.chk_newsletter = tk.BooleanVar(value=False)

        self.courses = [
            "CS.SE.0301 - Data Structures",
            "CS.SE.0305 - Database Systems",
            "CS.SE.0310 - Operating Systems",
            "CS.SE.0314 - Computer Networks",
            "CS.SE.0317 - Advanced Programming",
            "CS.SE.0320 - Software Engineering",
            "CS.SE.0325 - Web Development",
            "CS.SE.0330 - Artificial Intelligence",
            "CS.SE.0335 - Mobile App Development",
            "CS.SE.0340 - Human-Computer Interaction",
            "CS.SE.0345 - Cloud Computing",
            "CS.SE.0350 - Cybersecurity Fundamentals"
        ]

        self.build_ui()

    def build_ui(self):
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)

        header = tk.Frame(self.root, bg="#1e3a5f", padx=18, pady=12)
        header.grid(row=0, column=0, sticky="ew")
        tk.Label(
            header,
            text="Advanced Student Profile & Preferences",
            font=("Segoe UI", 15, "bold"),
            bg="#1e3a5f",
            fg="white"
        ).pack(anchor="w")
        tk.Label(
            header,
            text="Complete your academic profile, study preferences, and course enrollments",
            font=("Segoe UI", 9),
            bg="#1e3a5f",
            fg="#d0e1f9"
        ).pack(anchor="w")

        main_frame = tk.Frame(self.root, padx=16, pady=12)
        main_frame.grid(row=1, column=0, sticky="nsew")
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)

        identity_lf = tk.LabelFrame(
            main_frame,
            text=" 1. Student Identity ",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=10
        )
        identity_lf.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 10))
        identity_lf.columnconfigure(1, weight=1)
        identity_lf.columnconfigure(3, weight=1)

        tk.Label(identity_lf, text="Full Name:", font=("Segoe UI", 10)).grid(
            row=0, column=0, sticky="e", padx=(0, 6), pady=5
        )
        self.name_entry = tk.Entry(identity_lf, textvariable=self.name_var, font=("Segoe UI", 10))
        self.name_entry.grid(row=0, column=1, sticky="ew", padx=(0, 16), pady=5)

        tk.Label(identity_lf, text="Student ID:", font=("Segoe UI", 10)).grid(
            row=0, column=2, sticky="e", padx=(0, 6), pady=5
        )
        self.id_entry = tk.Entry(identity_lf, textvariable=self.student_id_var, font=("Segoe UI", 10))
        self.id_entry.grid(row=0, column=3, sticky="ew", pady=5)

        tk.Label(identity_lf, text="Academic Program:", font=("Segoe UI", 10)).grid(
            row=1, column=0, sticky="e", padx=(0, 6), pady=5
        )
        self.program_combo = ttk.Combobox(
            identity_lf,
            textvariable=self.program_var,
            state="readonly",
            font=("Segoe UI", 10),
            values=[
                "Software Engineering",
                "Computer Science",
                "Information Systems",
                "Data Science",
                "Cybersecurity"
            ]
        )
        self.program_combo.grid(row=1, column=1, columnspan=3, sticky="ew", pady=5)

        prefs_lf = tk.LabelFrame(
            main_frame,
            text=" 2. Study & Notification Preferences ",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=10
        )
        prefs_lf.grid(row=1, column=0, sticky="nsew", padx=(0, 8), pady=(0, 10))
        prefs_lf.columnconfigure(0, weight=1)

        tk.Label(
            prefs_lf,
            text="Preferred Study Mode:",
            font=("Segoe UI", 9, "bold")
        ).grid(row=0, column=0, sticky="w", pady=(0, 4))

        mode_frame = tk.Frame(prefs_lf)
        mode_frame.grid(row=1, column=0, sticky="w", pady=(0, 10))
        for mode in ("On-Campus", "Online", "Hybrid", "Evening"):
            tk.Radiobutton(
                mode_frame,
                text=mode,
                variable=self.study_mode_var,
                value=mode,
                font=("Segoe UI", 9)
            ).pack(side="left", padx=(0, 8))

        tk.Label(
            prefs_lf,
            text="Notification Channels:",
            font=("Segoe UI", 9, "bold")
        ).grid(row=2, column=0, sticky="w", pady=(0, 4))

        chk_frame = tk.Frame(prefs_lf)
        chk_frame.grid(row=3, column=0, sticky="w", pady=(0, 10))
        tk.Checkbutton(
            chk_frame, text="Email Alerts", variable=self.chk_email, font=("Segoe UI", 9)
        ).grid(row=0, column=0, sticky="w", padx=(0, 12))
        tk.Checkbutton(
            chk_frame, text="SMS Alerts", variable=self.chk_sms, font=("Segoe UI", 9)
        ).grid(row=0, column=1, sticky="w")
        tk.Checkbutton(
            chk_frame, text="LMS Portal", variable=self.chk_portal, font=("Segoe UI", 9)
        ).grid(row=1, column=0, sticky="w", padx=(0, 12))
        tk.Checkbutton(
            chk_frame, text="Department Newsletter", variable=self.chk_newsletter, font=("Segoe UI", 9)
        ).grid(row=1, column=1, sticky="w")

        self.hours_label = tk.Label(
            prefs_lf,
            text="Weekly Self-Study Goal: 15 hrs",
            font=("Segoe UI", 9, "bold")
        )
        self.hours_label.grid(row=4, column=0, sticky="w", pady=(0, 2))

        self.hours_scale = tk.Scale(
            prefs_lf,
            from_=5,
            to=40,
            orient="horizontal",
            variable=self.hours_var,
            command=self.update_hours_label
        )
        self.hours_scale.grid(row=5, column=0, sticky="ew")

        courses_lf = tk.LabelFrame(
            main_frame,
            text=" 3. Elective Course Selection ",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=10
        )
        courses_lf.grid(row=1, column=1, sticky="nsew", padx=(8, 0), pady=(0, 10))
        courses_lf.columnconfigure(0, weight=1)
        courses_lf.rowconfigure(1, weight=1)

        self.course_count_label = tk.Label(
            courses_lf,
            text="Select Courses (Selected: 0):",
            font=("Segoe UI", 9, "bold")
        )
        self.course_count_label.grid(row=0, column=0, sticky="w", pady=(0, 4))

        list_container = tk.Frame(courses_lf)
        list_container.grid(row=1, column=0, sticky="nsew")
        list_container.columnconfigure(0, weight=1)
        list_container.rowconfigure(0, weight=1)

        self.course_listbox = tk.Listbox(
            list_container,
            selectmode="multiple",
            exportselection=False,
            font=("Segoe UI", 9),
            height=8
        )
        self.course_listbox.grid(row=0, column=0, sticky="nsew")
        self.course_listbox.bind("<<ListboxSelect>>", self.on_course_select)

        scrollbar = tk.Scrollbar(list_container, orient="vertical", command=self.course_listbox.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.course_listbox.config(yscrollcommand=scrollbar.set)

        for course in self.courses:
            self.course_listbox.insert(tk.END, course)

        summary_lf = tk.LabelFrame(
            main_frame,
            text=" 4. Formatted Profile Summary ",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=8
        )
        summary_lf.grid(row=2, column=0, columnspan=2, sticky="nsew")
        summary_lf.columnconfigure(0, weight=1)
        summary_lf.rowconfigure(0, weight=1)

        self.summary_text = tk.Text(
            summary_lf,
            height=8,
            font=("Consolas", 9),
            state="disabled",
            bg="#f8fafc",
            wrap="word"
        )
        self.summary_text.grid(row=0, column=0, sticky="nsew")

        summary_scroll = tk.Scrollbar(summary_lf, orient="vertical", command=self.summary_text.yview)
        summary_scroll.grid(row=0, column=1, sticky="ns")
        self.summary_text.config(yscrollcommand=summary_scroll.set)

        footer = tk.Frame(self.root, padx=16, pady=10, bg="#eef2f6")
        footer.grid(row=2, column=0, sticky="ew")
        footer.columnconfigure(0, weight=1)

        self.status_label = tk.Label(
            footer,
            text="Ready — Fill out all required sections and click Save.",
            font=("Segoe UI", 9),
            bg="#eef2f6",
            fg="#334155"
        )
        self.status_label.grid(row=0, column=0, sticky="w")

        btn_box = tk.Frame(footer, bg="#eef2f6")
        btn_box.grid(row=0, column=1, sticky="e")

        tk.Button(
            btn_box,
            text="Save",
            width=11,
            bg="#1e3a5f",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            command=self.save_profile
        ).pack(side="left", padx=4)

        tk.Button(
            btn_box,
            text="Clear / Reset",
            width=12,
            font=("Segoe UI", 9),
            command=self.reset_form
        ).pack(side="left", padx=4)

        tk.Button(
            btn_box,
            text="Exit",
            width=10,
            font=("Segoe UI", 9),
            command=self.exit_app
        ).pack(side="left", padx=(4, 0))

        self.name_entry.focus_set()

    def update_hours_label(self, value):
        self.hours_label.config(text=f"Weekly Self-Study Goal: {value} hrs")

    def on_course_select(self, event=None):
        count = len(self.course_listbox.curselection())
        self.course_count_label.config(text=f"Select Courses (Selected: {count}):")

    def get_notifications(self):
        selected = []
        if self.chk_email.get():
            selected.append("Email Alerts")
        if self.chk_sms.get():
            selected.append("SMS Alerts")
        if self.chk_portal.get():
            selected.append("LMS Portal")
        if self.chk_newsletter.get():
            selected.append("Department Newsletter")
        return selected

    def validate_inputs(self):
        name = self.name_var.get().strip()
        student_id = self.student_id_var.get().strip()
        program = self.program_var.get().strip()
        study_mode = self.study_mode_var.get().strip()
        notifications = self.get_notifications()
        selected_indices = self.course_listbox.curselection()

        if not name:
            return False, "Full Name is required."
        if not student_id:
            return False, "Student ID is required."
        if not program:
            return False, "Please select an Academic Program."
        if not study_mode:
            return False, "Please choose a Preferred Study Mode."
        if not notifications:
            return False, "Select at least one Notification Channel."
        if not selected_indices:
            return False, "Select at least one Elective Course."
        return True, ""

    def save_profile(self):
        is_valid, error_msg = self.validate_inputs()
        if not is_valid:
            self.status_label.config(text=f"Validation Error: {error_msg}", fg="#b91c1c")
            messagebox.showwarning("Incomplete Profile", error_msg)
            return

        selected_courses = [self.course_listbox.get(i) for i in self.course_listbox.curselection()]
        notifications = self.get_notifications()

        summary_lines = [
            "============================================================",
            "             STUDENT PROFILE & PREFERENCES SUMMARY          ",
            "============================================================",
            f"Full Name          : {self.name_var.get().strip()}",
            f"Student ID         : {self.student_id_var.get().strip()}",
            f"Academic Program   : {self.program_var.get()}",
            f"Study Mode         : {self.study_mode_var.get()}",
            f"Weekly Study Goal  : {self.hours_var.get()} hours/week",
            f"Notifications      : {', '.join(notifications)}",
            f"Selected Courses ({len(selected_courses)}):",
        ]
        for idx, course in enumerate(selected_courses, start=1):
            summary_lines.append(f"   {idx}. {course}")
        summary_lines.append("============================================================")

        formatted_report = "\n".join(summary_lines)

        self.summary_text.config(state="normal")
        self.summary_text.delete("1.0", tk.END)
        self.summary_text.insert("1.0", formatted_report)
        self.summary_text.config(state="disabled")

        self.status_label.config(text="Profile validated and saved successfully.", fg="#15803d")

    def reset_form(self):
        self.name_var.set("")
        self.student_id_var.set("")
        self.program_var.set("")
        self.study_mode_var.set("")
        self.hours_var.set(15)
        self.update_hours_label(15)

        self.chk_email.set(False)
        self.chk_sms.set(False)
        self.chk_portal.set(True)
        self.chk_newsletter.set(False)

        self.course_listbox.selection_clear(0, tk.END)
        self.on_course_select()

        self.summary_text.config(state="normal")
        self.summary_text.delete("1.0", tk.END)
        self.summary_text.config(state="disabled")

        self.status_label.config(text="Form reset to default values.", fg="#334155")
        self.name_entry.focus_set()

    def exit_app(self):
        if messagebox.askyesno("Confirm Exit", "Are you sure you want to exit?"):
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentProfilePreferencesApp(root)
    root.mainloop()
