import tkinter as tk
from tkinter import filedialog, messagebox


class NotesEditorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Notes Editor")
        self.root.geometry("550x420")
        self.root.minsize(420, 300)
        self.is_disabled = False

        self.create_widgets()

    def create_widgets(self):
        header_frame = tk.Frame(self.root, bg="#34495e", pady=10, padx=15)
        header_frame.pack(fill="x")

        tk.Label(
            header_frame,
            text="Lecture Notes Editor",
            bg="#34495e",
            fg="white",
            font=("Arial", 13, "bold"),
        ).pack(side="left")

        self.status_label = tk.Label(
            header_frame,
            text="Status: Enabled",
            bg="#34495e",
            fg="#ecf0f1",
            font=("Arial", 10),
        )
        self.status_label.pack(side="right")

        editor_frame = tk.Frame(self.root, padx=15, pady=10)
        editor_frame.pack(fill="both", expand=True)

        scrollbar = tk.Scrollbar(editor_frame)
        scrollbar.pack(side="right", fill="y")

        self.text_editor = tk.Text(
            editor_frame,
            wrap="word",
            font=("Consolas", 11),
            yscrollcommand=scrollbar.set,
        )
        self.text_editor.pack(fill="both", expand=True)
        scrollbar.config(command=self.text_editor.yview)

        action_frame = tk.Frame(self.root, padx=15, pady=10, bg="#ecf0f1")
        action_frame.pack(fill="x")

        tk.Button(action_frame, text="Insert Sample Text", command=self.insert_sample).pack(side="left", padx=4)
        tk.Button(action_frame, text="Clear", command=self.clear_text).pack(side="left", padx=4)

        self.toggle_btn = tk.Button(action_frame, text="Disable", command=self.toggle_state)
        self.toggle_btn.pack(side="left", padx=4)

        tk.Button(action_frame, text="Load File", command=self.load_notes).pack(side="right", padx=4)
        tk.Button(action_frame, text="Save File", command=self.save_notes).pack(side="right", padx=4)

    def insert_sample(self):
        if self.is_disabled:
            return
        sample = (
            "CS.SE.0317 - Advanced Programming\n"
            "Lecture 6: GUI Controls & Layouts\n"
            "- Text widgets support multi-line input and scrolling.\n"
            "- Use pack(fill='both', expand=True) for dynamic resizing.\n"
        )
        self.text_editor.insert(tk.END, sample)
        self.status_label.config(text="Status: Sample text inserted")

    def clear_text(self):
        if self.is_disabled:
            return
        self.text_editor.delete("1.0", tk.END)
        self.status_label.config(text="Status: Editor cleared")

    def toggle_state(self):
        if not self.is_disabled:
            self.text_editor.config(state="disabled", bg="#f0f0f0")
            self.toggle_btn.config(text="Enable")
            self.status_label.config(text="Status: Disabled (Read-Only)")
            self.is_disabled = True
        else:
            self.text_editor.config(state="normal", bg="white")
            self.toggle_btn.config(text="Disable")
            self.status_label.config(text="Status: Enabled")
            self.is_disabled = False

    def save_notes(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],
        )
        if file_path:
            content = self.text_editor.get("1.0", tk.END)
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(content)
            self.status_label.config(text="Status: Saved to file")

    def load_notes(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],
        )
        if file_path:
            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()
            if self.is_disabled:
                self.toggle_state()
            self.text_editor.delete("1.0", tk.END)
            self.text_editor.insert("1.0", content)
            self.status_label.config(text="Status: Loaded from file")


if __name__ == "__main__":
    root = tk.Tk()
    app = NotesEditorApp(root)
    root.mainloop()
