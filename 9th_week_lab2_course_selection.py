import tkinter as tk
from tkinter import ttk, messagebox


class CourseSelectionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Practical Lab 2 - Course Selection")
        self.root.geometry("540x520")
        self.root.minsize(480, 460)

        self.courses = [
            "CS.SE.0101 - Introduction to Programming",
            "CS.SE.0102 - Object-Oriented Programming",
            "CS.SE.0201 - Data Structures & Algorithms",
            "CS.SE.0202 - Database Management Systems",
            "CS.SE.0205 - Operating Systems",
            "CS.SE.0210 - Computer Networks",
            "CS.SE.0301 - Software Engineering",
            "CS.SE.0305 - Web Application Development",
            "CS.SE.0310 - Mobile App Development",
            "CS.SE.0317 - Advanced Programming",
            "CS.SE.0401 - Artificial Intelligence",
            "CS.SE.0405 - Machine Learning",
            "CS.SE.0410 - Information Security",
            "CS.SE.0415 - Cloud Computing",
        ]
        self.semester_var = tk.StringVar(value="Semester 5")

        self._build_ui()

    def _build_ui(self):
        header = tk.Frame(self.root, bg="#1f3a52", pady=10)
        header.pack(fill="x")
        tk.Label(
            header,
            text="University Course Registration",
            bg="#1f3a52",
            fg="white",
            font=("Segoe UI", 13, "bold"),
        ).pack()

        content = tk.Frame(self.root, padx=20, pady=12)
        content.pack(fill="both", expand=True)
        content.columnconfigure(1, weight=1)
        content.rowconfigure(2, weight=1)

        tk.Label(
            content, text="Select Semester:", font=("Segoe UI", 10, "bold")
        ).grid(row=0, column=0, sticky="w", pady=(0, 10))

        sem_combo = ttk.Combobox(
            content,
            textvariable=self.semester_var,
            values=[f"Semester {i}" for i in range(1, 9)],
            state="readonly",
        )
        sem_combo.grid(row=0, column=1, sticky="ew", pady=(0, 10))

        top_info = tk.Frame(content)
        top_info.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(0, 4))
        tk.Label(
            top_info,
            text="Available Courses (Multi-Select):",
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left")
        self.count_label = tk.Label(
            top_info,
            text="Selected: 0",
            font=("Segoe UI", 10, "bold"),
            fg="#2980b9",
        )
        self.count_label.pack(side="right")

        list_frame = tk.Frame(content)
        list_frame.grid(row=2, column=0, columnspan=2, sticky="nsew")
        list_frame.rowconfigure(0, weight=1)
        list_frame.columnconfigure(0, weight=1)

        self.course_listbox = tk.Listbox(
            list_frame,
            selectmode=tk.MULTIPLE,
            exportselection=False,
            font=("Segoe UI", 10),
        )
        self.course_listbox.grid(row=0, column=0, sticky="nsew")

        scrollbar = tk.Scrollbar(
            list_frame, orient="vertical", command=self.course_listbox.yview
        )
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.course_listbox.config(yscrollcommand=scrollbar.set)

        for course in self.courses:
            self.course_listbox.insert(tk.END, course)

        self.course_listbox.bind("<<ListboxSelect>>", self.on_listbox_select)

        btn_frame = tk.Frame(content)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=10)
        tk.Button(
            btn_frame,
            text="Confirm Selection",
            width=16,
            bg="#2980b9",
            fg="white",
            command=self.show_selection,
        ).pack(side="left", padx=8)
        tk.Button(
            btn_frame,
            text="Clear Selection",
            width=16,
            bg="#7f8c8d",
            fg="white",
            command=self.clear_selection,
        ).pack(side="left", padx=8)

        self.output_text = tk.Text(
            content, height=6, state="disabled", bg="#f4f6f7", padx=10, pady=8
        )
        self.output_text.grid(row=4, column=0, columnspan=2, sticky="ew")

    def on_listbox_select(self, event=None):
        count = len(self.course_listbox.curselection())
        self.count_label.config(text=f"Selected: {count}")

    def show_selection(self):
        indices = self.course_listbox.curselection()
        if not indices:
            messagebox.showwarning(
                "No Courses Selected", "Please select at least one course."
            )
            return

        selected_courses = [self.course_listbox.get(i) for i in indices]
        semester = self.semester_var.get()
        formatted = f"Semester: {semester} ({len(selected_courses)} courses)\n"
        formatted += "-" * 42 + "\n"
        formatted += "\n".join(f"• {c}" for c in selected_courses)

        self.output_text.config(state="normal")
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", formatted)
        self.output_text.config(state="disabled")

    def clear_selection(self):
        self.course_listbox.selection_clear(0, tk.END)
        self.on_listbox_select()
        self.output_text.config(state="normal")
        self.output_text.delete("1.0", tk.END)
        self.output_text.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    CourseSelectionApp(root)
    root.mainloop()
