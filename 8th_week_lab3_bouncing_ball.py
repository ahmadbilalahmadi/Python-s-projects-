import tkinter as tk


class BouncingBallApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Bouncing Ball Animation")
        self.root.resizable(False, False)

        self.canvas_width = 600
        self.canvas_height = 380
        self.ball_radius = 18

        self.dx = 4.0
        self.dy = 3.0
        self.running = False
        self.after_id = None

        self.canvas = tk.Canvas(self.root, width=self.canvas_width, height=self.canvas_height, bg="#1e293b")
        self.canvas.pack(padx=12, pady=(12, 8))

        self.ball = self.canvas.create_oval(0, 0, 0, 0, fill="#f59e0b", outline="#fef3c7", width=2)
        self.reset_ball_position()

        controls = tk.Frame(self.root, pady=8)
        controls.pack()

        tk.Button(controls, text="Start", width=9, bg="#16a34a", fg="white", command=self.start).pack(side="left", padx=4)
        tk.Button(controls, text="Pause", width=9, bg="#eab308", fg="black", command=self.pause).pack(side="left", padx=4)
        tk.Button(controls, text="Reset", width=9, bg="#dc2626", fg="white", command=self.reset).pack(side="left", padx=4)
        tk.Button(controls, text="Faster", width=9, bg="#2563eb", fg="white", command=self.faster).pack(side="left", padx=(16, 4))
        tk.Button(controls, text="Slower", width=9, bg="#64748b", fg="white", command=self.slower).pack(side="left", padx=4)

        self.status_label = tk.Label(self.root, text="", bg="#e2e8f0", anchor="w", padx=12, pady=5)
        self.status_label.pack(fill="x")
        self.update_status()

    def reset_ball_position(self):
        cx = self.canvas_width // 2
        cy = self.canvas_height // 2
        r = self.ball_radius
        self.canvas.coords(self.ball, cx - r, cy - r, cx + r, cy + r)

    def start(self):
        if not self.running:
            self.running = True
            self.update_status()
            self.animate()

    def pause(self):
        self.running = False
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None
        self.update_status()

    def reset(self):
        self.pause()
        self.dx = 4.0
        self.dy = 3.0
        self.reset_ball_position()
        self.update_status()

    def faster(self):
        self.dx *= 1.25
        self.dy *= 1.25
        self.update_status()

    def slower(self):
        if abs(self.dx) > 1.0 and abs(self.dy) > 1.0:
            self.dx *= 0.8
            self.dy *= 0.8
            self.update_status()

    def animate(self):
        if not self.running:
            return

        x1, y1, x2, y2 = self.canvas.coords(self.ball)

        if x1 + self.dx <= 0 or x2 + self.dx >= self.canvas_width:
            self.dx = -self.dx

        if y1 + self.dy <= 0 or y2 + self.dy >= self.canvas_height:
            self.dy = -self.dy

        self.canvas.move(self.ball, self.dx, self.dy)
        self.after_id = self.root.after(16, self.animate)

    def update_status(self):
        state = "Running" if self.running else "Paused"
        self.status_label.config(text=f"State: {state} | Velocity: dx={self.dx:.2f}, dy={self.dy:.2f}")


if __name__ == "__main__":
    root = tk.Tk()
    app = BouncingBallApp(root)
    root.mainloop()
