import tkinter as tk


class MouseEventTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Mouse Event Tracker")
        self.root.geometry("520x420")
        self.double_click_count = 0

        header = tk.Frame(self.root, bg="#2c3e50", pady=10)
        header.pack(fill="x")
        tk.Label(
            header,
            text="Mouse Event Tracker",
            font=("Segoe UI", 14, "bold"),
            bg="#2c3e50",
            fg="white",
        ).pack()

        info_frame = tk.Frame(self.root, padx=15, pady=10)
        info_frame.pack(fill="x")

        self.coords_label = tk.Label(
            info_frame,
            text="Coordinates: (x: -, y: -)",
            font=("Segoe UI", 11),
            anchor="w",
        )
        self.coords_label.pack(fill="x", pady=2)

        self.click_label = tk.Label(
            info_frame,
            text="Last Click: None",
            font=("Segoe UI", 11),
            anchor="w",
        )
        self.click_label.pack(fill="x", pady=2)

        self.double_click_label = tk.Label(
            info_frame,
            text="Double Click Count: 0",
            font=("Segoe UI", 11),
            anchor="w",
        )
        self.double_click_label.pack(fill="x", pady=2)

        self.track_area = tk.Frame(
            self.root,
            bg="#dfe6e9",
            bd=2,
            relief="groove",
            cursor="crosshair",
        )
        self.track_area.pack(fill="both", expand=True, padx=15, pady=10)

        self.area_hint = tk.Label(
            self.track_area,
            text="Move, Click, or Double-Click inside this area",
            font=("Segoe UI", 11, "italic"),
            bg="#dfe6e9",
            fg="#636e72",
        )
        self.area_hint.place(relx=0.5, rely=0.5, anchor="center")

        self.status_label = tk.Label(
            self.root,
            text="Status: Mouse outside tracking area",
            font=("Segoe UI", 10, "bold"),
            bg="#ecf0f1",
            fg="#2d3436",
            anchor="w",
            padx=12,
            pady=6,
        )
        self.status_label.pack(fill="x", side="bottom")

        self.track_area.bind("<Motion>", self.on_motion)
        self.track_area.bind("<Button-1>", self.on_left_click)
        self.track_area.bind("<Double-Button-1>", self.on_double_click)
        self.track_area.bind("<Enter>", self.on_enter)
        self.track_area.bind("<Leave>", self.on_leave)

        self.area_hint.bind("<Motion>", self.on_hint_motion)
        self.area_hint.bind("<Button-1>", self.on_left_click)
        self.area_hint.bind("<Double-Button-1>", self.on_double_click)

    def on_motion(self, event):
        self.coords_label.config(text=f"Coordinates: (x: {event.x}, y: {event.y})")

    def on_hint_motion(self, event):
        frame_x = event.x + self.area_hint.winfo_x()
        frame_y = event.y + self.area_hint.winfo_y()
        self.coords_label.config(text=f"Coordinates: (x: {frame_x}, y: {frame_y})")

    def on_left_click(self, event):
        self.click_label.config(text=f"Last Click: Left Click at ({event.x}, {event.y})")

    def on_double_click(self, event):
        self.double_click_count += 1
        self.double_click_label.config(text=f"Double Click Count: {self.double_click_count}")

    def on_enter(self, event):
        self.track_area.config(bg="#d1f2eb")
        self.area_hint.config(bg="#d1f2eb")
        self.status_label.config(text="Status: Mouse entered tracking area", fg="#0e6251")

    def on_leave(self, event):
        self.track_area.config(bg="#dfe6e9")
        self.area_hint.config(bg="#dfe6e9")
        self.coords_label.config(text="Coordinates: (x: -, y: -)")
        self.status_label.config(text="Status: Mouse left tracking area", fg="#922b21")


if __name__ == "__main__":
    root = tk.Tk()
    app = MouseEventTracker(root)
    root.mainloop()
