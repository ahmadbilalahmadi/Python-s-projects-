import tkinter as tk


class KeyboardEventViewer:
    def __init__(self, root):
        self.root = root
        self.root.title("Keyboard Event Viewer")
        self.root.geometry("520x380")

        header = tk.Frame(self.root, bg="#34495e", pady=10)
        header.pack(fill="x")
        tk.Label(
            header,
            text="Keyboard Event Viewer",
            font=("Segoe UI", 14, "bold"),
            bg="#34495e",
            fg="white",
        ).pack()

        display_frame = tk.Frame(self.root, padx=20, pady=15)
        display_frame.pack(fill="both", expand=True)

        self.last_key_label = tk.Label(
            display_frame,
            text="Last Key Pressed: None",
            font=("Segoe UI", 16, "bold"),
            fg="#2c3e50",
        )
        self.last_key_label.pack(pady=(5, 10))

        self.details_label = tk.Label(
            display_frame,
            text="keysym: -   |   char: -",
            font=("Consolas", 12),
            bg="#f4f6f7",
            padx=15,
            pady=10,
            relief="ridge",
        )
        self.details_label.pack(fill="x", pady=5)

        self.source_label = tk.Label(
            display_frame,
            text="Event Source: Waiting for key press...",
            font=("Segoe UI", 10),
            fg="#566573",
        )
        self.source_label.pack(pady=5)

        entry_frame = tk.Frame(display_frame, pady=12)
        entry_frame.pack(fill="x")

        tk.Label(
            entry_frame,
            text="Test Entry (Focus here vs clicking outside to compare):",
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w", pady=(0, 4))

        self.test_entry = tk.Entry(entry_frame, font=("Segoe UI", 11))
        self.test_entry.pack(fill="x")

        btn_frame = tk.Frame(display_frame)
        btn_frame.pack(pady=8)
        tk.Button(
            btn_frame,
            text="Unfocus Entry (Focus Root)",
            command=lambda: self.root.focus_set(),
            padx=10,
            pady=4,
        ).pack()

        self.status_label = tk.Label(
            self.root,
            text="Shortcuts: Press Esc to clear display | Press Ctrl+S to save",
            font=("Segoe UI", 10),
            bg="#ecf0f1",
            fg="#2c3e50",
            anchor="w",
            padx=12,
            pady=6,
        )
        self.status_label.pack(fill="x", side="bottom")

        self.root.bind("<KeyPress>", self.on_key_press)
        self.root.bind("<Escape>", self.on_escape)
        self.root.bind("<Control-s>", self.on_save)
        self.root.bind("<Control-S>", self.on_save)

    def on_key_press(self, event):
        char_display = repr(event.char) if event.char else "'' (non-printable)"
        widget_name = "Entry Widget" if event.widget == self.test_entry else "Root Window"

        self.last_key_label.config(text=f"Last Key Pressed: {event.keysym}")
        self.details_label.config(text=f"keysym: {event.keysym}   |   char: {char_display}")
        self.source_label.config(text=f"Event Source: {widget_name} (widget={event.widget})")

    def on_escape(self, event):
        self.last_key_label.config(text="Last Key Pressed: None")
        self.details_label.config(text="keysym: -   |   char: -")
        self.source_label.config(text="Event Source: Display cleared via Escape")
        self.status_label.config(text="Display cleared.", fg="#2c3e50")

    def on_save(self, event):
        self.status_label.config(text="Status: Saved!", fg="#1e8449")
        return "break"


if __name__ == "__main__":
    root = tk.Tk()
    app = KeyboardEventViewer(root)
    root.mainloop()
