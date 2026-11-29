import random
import tkinter as tk


class StarCollectorGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Star Collector - Mini Animation Game")
        self.root.resizable(False, False)

        self.width = 640
        self.height = 420
        self.running = False
        self.after_id = None
        self.score = 0
        self.speed_multiplier = 1.0
        self.player_step = 24
        self.hazard_dx = 4.0
        self.hazard_dy = 3.2

        self._build_ui()
        self._bind_events()
        self.reset_game()

    def _build_ui(self):
        header_frame = tk.Frame(self.root, bg="#1e293b", padx=14, pady=10)
        header_frame.pack(fill="x")

        tk.Label(
            header_frame,
            text="Star Collector Arena",
            font=("Segoe UI", 13, "bold"),
            bg="#1e293b",
            fg="#f8fafc",
        ).pack(side="left")

        self.score_label = tk.Label(
            header_frame,
            text="Score: 0",
            font=("Segoe UI", 11, "bold"),
            bg="#1e293b",
            fg="#facc15",
        )
        self.score_label.pack(side="right", padx=(12, 0))

        self.coords_label = tk.Label(
            header_frame,
            text="Player: (320, 210)",
            font=("Segoe UI", 10),
            bg="#1e293b",
            fg="#cbd5e1",
        )
        self.coords_label.pack(side="right", padx=12)

        canvas_frame = tk.Frame(self.root, bg="#0f172a", padx=10, pady=10)
        canvas_frame.pack()

        self.canvas = tk.Canvas(
            canvas_frame,
            width=self.width,
            height=self.height,
            bg="#0f172a",
            highlightthickness=2,
            highlightbackground="#334155",
        )
        self.canvas.pack()

        control_frame = tk.Frame(self.root, bg="#e2e8f0", padx=14, pady=10)
        control_frame.pack(fill="x")

        self.start_btn = tk.Button(
            control_frame,
            text="Start",
            width=10,
            bg="#16a34a",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            command=self.start_game,
        )
        self.start_btn.pack(side="left", padx=(0, 6))

        self.pause_btn = tk.Button(
            control_frame,
            text="Pause",
            width=10,
            bg="#d97706",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            command=self.pause_game,
        )
        self.pause_btn.pack(side="left", padx=6)

        self.reset_btn = tk.Button(
            control_frame,
            text="Reset",
            width=10,
            bg="#dc2626",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            command=self.reset_game,
        )
        self.reset_btn.pack(side="left", padx=6)

        self.status_label = tk.Label(
            control_frame,
            text="Arrows/WASD: Move | Click/Drag: Teleport | Space: Pause | R: Reset",
            font=("Segoe UI", 9),
            bg="#e2e8f0",
            fg="#1e293b",
        )
        self.status_label.pack(side="right")

    def _bind_events(self):
        self.root.bind("<Up>", lambda e: self.move_player(0, -self.player_step))
        self.root.bind("<Down>", lambda e: self.move_player(0, self.player_step))
        self.root.bind("<Left>", lambda e: self.move_player(-self.player_step, 0))
        self.root.bind("<Right>", lambda e: self.move_player(self.player_step, 0))
        self.root.bind("<w>", lambda e: self.move_player(0, -self.player_step))
        self.root.bind("<s>", lambda e: self.move_player(0, self.player_step))
        self.root.bind("<a>", lambda e: self.move_player(-self.player_step, 0))
        self.root.bind("<d>", lambda e: self.move_player(self.player_step, 0))
        self.root.bind("<space>", self.toggle_pause)
        self.root.bind("<r>", lambda e: self.reset_game())
        self.root.bind("<R>", lambda e: self.reset_game())

        self.canvas.bind("<Button-1>", self.handle_canvas_click)
        self.canvas.bind("<B1-Motion>", self.handle_canvas_drag)

    def _spawn_objects(self):
        self.canvas.delete("all")

        for _ in range(18):
            bx = random.randint(10, self.width - 10)
            by = random.randint(10, self.height - 10)
            self.canvas.create_oval(
                bx, by, bx + 2, by + 2, fill="#475569", outline="", tags=("backdrop",)
            )

        px, py = self.width // 2, self.height // 2
        self.player_id = self.canvas.create_rectangle(
            px - 16,
            py - 16,
            px + 16,
            py + 16,
            fill="#38bdf8",
            outline="#e0f2fe",
            width=2,
            tags=("player", "entity"),
        )

        self.target_id = self.canvas.create_oval(
            0, 0, 24, 24, fill="#facc15", outline="#fef08a", width=2, tags=("target", "entity")
        )
        self._relocate_target()

        self.hazard_id = self.canvas.create_polygon(
            80, 50, 102, 88, 58, 88,
            fill="#ef4444",
            outline="#fecaca",
            width=2,
            tags=("hazard", "entity"),
        )

    def _relocate_target(self):
        margin = 35
        tx = random.randint(margin, self.width - margin)
        ty = random.randint(margin, self.height - margin)
        self.canvas.coords(self.target_id, tx - 12, ty - 12, tx + 12, ty + 12)

    def _clamp_player_to_bounds(self):
        x1, y1, x2, y2 = self.canvas.coords(self.player_id)
        dx, dy = 0, 0
        if x1 < 0:
            dx = -x1
        elif x2 > self.width:
            dx = self.width - x2
        if y1 < 0:
            dy = -y1
        elif y2 > self.height:
            dy = self.height - y2
        if dx != 0 or dy != 0:
            self.canvas.move("player", dx, dy)

    def _update_hud(self):
        x1, y1, x2, y2 = self.canvas.coords(self.player_id)
        cx = int((x1 + x2) / 2)
        cy = int((y1 + y2) / 2)
        self.score_label.config(text=f"Score: {self.score}")
        self.coords_label.config(text=f"Player: ({cx}, {cy})")

    def move_player(self, dx, dy):
        if not self.running:
            return
        self.canvas.move("player", dx, dy)
        self._clamp_player_to_bounds()
        self._update_hud()
        self._check_collisions()

    def handle_canvas_click(self, event):
        if not self.running:
            self.start_game()
        self._move_player_to(event.x, event.y)

    def handle_canvas_drag(self, event):
        if not self.running:
            return
        self._move_player_to(event.x, event.y)

    def _move_player_to(self, x, y):
        half = 16
        self.canvas.coords(self.player_id, x - half, y - half, x + half, y + half)
        self._clamp_player_to_bounds()
        self._update_hud()
        self._check_collisions()

    def _animate_step(self):
        if not self.running:
            return

        self.canvas.move("hazard", self.hazard_dx * self.speed_multiplier, self.hazard_dy * self.speed_multiplier)
        hx1, hy1, hx2, hy2 = self.canvas.bbox("hazard")

        if hx1 <= 0:
            self.hazard_dx = abs(self.hazard_dx)
        elif hx2 >= self.width:
            self.hazard_dx = -abs(self.hazard_dx)

        if hy1 <= 0:
            self.hazard_dy = abs(self.hazard_dy)
        elif hy2 >= self.height:
            self.hazard_dy = -abs(self.hazard_dy)

        self._check_collisions()
        if self.running:
            self.after_id = self.root.after(25, self._animate_step)

    def _check_collisions(self):
        px1, py1, px2, py2 = self.canvas.coords(self.player_id)
        overlapping = self.canvas.find_overlapping(px1, py1, px2, py2)

        if self.target_id in overlapping:
            self.score += 10
            self.speed_multiplier = min(2.4, 1.0 + self.score * 0.01)
            self._relocate_target()
            self._update_hud()
            self.status_label.config(text="Star collected! +10 points")

        if self.hazard_id in overlapping:
            self.score = max(0, self.score - 5)
            self._update_hud()
            self.status_label.config(text="Hit red hazard! -5 points")
            self.canvas.move("hazard", -self.hazard_dx * 8, -self.hazard_dy * 8)

    def start_game(self):
        if not self.running:
            self.running = True
            self.status_label.config(text="Game running — Collect yellow stars, avoid red triangle!")
            self._animate_step()

    def pause_game(self):
        if self.running:
            self.running = False
            if self.after_id is not None:
                self.root.after_cancel(self.after_id)
                self.after_id = None
            self.status_label.config(text="Paused — Press Start or Space to resume")

    def toggle_pause(self, event=None):
        if self.running:
            self.pause_game()
        else:
            self.start_game()

    def reset_game(self):
        self.running = False
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None
        self.score = 0
        self.speed_multiplier = 1.0
        self.hazard_dx = 4.0
        self.hazard_dy = 3.2
        self._spawn_objects()
        self._update_hud()
        self.status_label.config(text="Ready — Press Start or click Canvas to play")


if __name__ == "__main__":
    root = tk.Tk()
    StarCollectorGame(root)
    root.mainloop()
