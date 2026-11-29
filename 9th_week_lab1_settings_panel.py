import tkinter as tk
from tkinter import ttk


class SettingsPanelApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Practical Lab 1 - Settings Panel")
        self.root.geometry("500x520")
        self.root.minsize(460, 480)

        self.email_var = tk.BooleanVar(value=True)
        self.sms_var = tk.BooleanVar(value=False)
        self.desktop_var = tk.BooleanVar(value=True)
        self.theme_var = tk.StringVar(value="System")
        self.volume_var = tk.IntVar(value=70)
        self.language_var = tk.StringVar(value="English")

        self._build_ui()
        self.save_settings()

    def _build_ui(self):
        header = tk.Frame(self.root, bg="#2c3e50", pady=10)
        header.pack(fill="x")
        tk.Label(
            header,
            text="Application Settings Panel",
            bg="#2c3e50",
            fg="white",
            font=("Segoe UI", 13, "bold"),
        ).pack()

        main_frame = tk.Frame(self.root, padx=20, pady=12)
        main_frame.pack(fill="both", expand=True)
        main_frame.columnconfigure(1, weight=1)

        tk.Label(
            main_frame, text="Notifications:", font=("Segoe UI", 10, "bold")
        ).grid(row=0, column=0, sticky="nw", pady=6)
        notif_frame = tk.Frame(main_frame)
        notif_frame.grid(row=0, column=1, sticky="w", pady=6)
        tk.Checkbutton(notif_frame, text="Email", variable=self.email_var).pack(
            side="left", padx=(0, 10)
        )
        tk.Checkbutton(notif_frame, text="SMS", variable=self.sms_var).pack(
            side="left", padx=(0, 10)
        )
        tk.Checkbutton(notif_frame, text="Desktop", variable=self.desktop_var).pack(
            side="left"
        )

        tk.Label(main_frame, text="Theme:", font=("Segoe UI", 10, "bold")).grid(
            row=1, column=0, sticky="nw", pady=6
        )
        theme_frame = tk.Frame(main_frame)
        theme_frame.grid(row=1, column=1, sticky="w", pady=6)
        for option in ("Light", "Dark", "System"):
            tk.Radiobutton(
                theme_frame, text=option, value=option, variable=self.theme_var
            ).pack(side="left", padx=(0, 12))

        tk.Label(
            main_frame, text="Notification Volume:", font=("Segoe UI", 10, "bold")
        ).grid(row=2, column=0, sticky="w", pady=6)
        volume_scale = tk.Scale(
            main_frame,
            from_=0,
            to=100,
            orient="horizontal",
            variable=self.volume_var,
        )
        volume_scale.grid(row=2, column=1, sticky="ew", pady=6)

        tk.Label(main_frame, text="Language:", font=("Segoe UI", 10, "bold")).grid(
            row=3, column=0, sticky="w", pady=6
        )
        lang_combo = ttk.Combobox(
            main_frame,
            textvariable=self.language_var,
            values=("English", "Pashto", "Dari", "Arabic", "French", "Spanish"),
            state="readonly",
        )
        lang_combo.grid(row=3, column=1, sticky="ew", pady=6)

        btn_frame = tk.Frame(main_frame)
        btn_frame.grid(row=4, column=0, columnspan=2, pady=12)
        tk.Button(
            btn_frame,
            text="Save",
            width=12,
            bg="#27ae60",
            fg="white",
            command=self.save_settings,
        ).pack(side="left", padx=8)
        tk.Button(
            btn_frame,
            text="Reset",
            width=12,
            bg="#e67e22",
            fg="white",
            command=self.reset_settings,
        ).pack(side="left", padx=8)

        tk.Label(
            main_frame, text="Selected Settings Summary:", font=("Segoe UI", 10, "bold")
        ).grid(row=5, column=0, columnspan=2, sticky="w", pady=(6, 4))

        self.summary_text = tk.Text(
            main_frame, height=8, state="disabled", bg="#f8f9fa", padx=10, pady=8
        )
        self.summary_text.grid(row=6, column=0, columnspan=2, sticky="nsew")
        main_frame.rowconfigure(6, weight=1)

    def save_settings(self):
        active_notifs = []
        if self.email_var.get():
            active_notifs.append("Email")
        if self.sms_var.get():
            active_notifs.append("SMS")
        if self.desktop_var.get():
            active_notifs.append("Desktop")

        notif_str = ", ".join(active_notifs) if active_notifs else "None"
        summary = (
            f"Notifications : {notif_str}\n"
            f"Theme         : {self.theme_var.get()}\n"
            f"Volume        : {self.volume_var.get()}%\n"
            f"Language      : {self.language_var.get()}"
        )
        self._update_summary(summary)

    def reset_settings(self):
        self.email_var.set(True)
        self.sms_var.set(False)
        self.desktop_var.set(True)
        self.theme_var.set("System")
        self.volume_var.set(70)
        self.language_var.set("English")
        self.save_settings()

    def _update_summary(self, text):
        self.summary_text.config(state="normal")
        self.summary_text.delete("1.0", tk.END)
        self.summary_text.insert("1.0", text)
        self.summary_text.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    SettingsPanelApp(root)
    root.mainloop()
