import tkinter as tk


class KeyboardControlledPlayer:
    def __init__(self, root):
        self.root = root
        self.root.title("Keyboard-Controlled Player")
        self.root.resizable(False, False)

        self.canvas_width = 600
        self.canvas_height = 400
        self.player_size = 40
        self.base_step = 10
        self.shift_step = 25
        self.shift_pressed = False

        self.canvas = tk.Canvas(self.root, width=self.canvas_width, height=self.canvas_height, bg="#0f172a")
        self.canvas.pack(padx=12, pady=(12, 6))

        self.start_x = (self.canvas_width - self.player_size) // 2
        self.start_y = (self.canvas_height - self.player_size) // 2

        self.player = self.canvas.create_rectangle(
            self.start_x,
            self.start_y,
            self.start_x + self.player_size,
            self.start_y + self.player_size,
            fill="#38bdf8",
            outline="white",
            width=2
        )

        self.status_label = tk.Label(self.root, text="", font=("Segoe UI", 10), bg="#e2e8f0", anchor="w", padx=12, pady=6)
        self.status_label.pack(fill="x")

        self.root.bind("<KeyPress-Up>", lambda e: self.move_player(0, -1))
        self.root.bind("<KeyPress-Down>", lambda e: self.move_player(0, 1))
        self.root.bind("<KeyPress-Left>", lambda e: self.move_player(-1, 0))
        self.root.bind("<KeyPress-Right>", lambda e: self.move_player(1, 0))
        self.root.bind("<KeyPress-Shift_L>", self.on_shift_press)
        self.root.bind("<KeyPress-Shift_R>", self.on_shift_press)
        self.root.bind("<KeyRelease-Shift_L>", self.on_shift_release)
        self.root.bind("<KeyRelease-Shift_R>", self.on_shift_release)
        self.root.bind("<r>", self.reset_player)
        self.root.bind("<R>", self.reset_player)

        self.update_status()

    def on_shift_press(self, event):
        self.shift_pressed = True
        self.update_status()

    def on_shift_release(self, event):
        self.shift_pressed = False
        self.update_status()

    def move_player(self, dir_x, dir_y):
        step = self.shift_step if self.shift_pressed else self.base_step
        x1, y1, x2, y2 = self.canvas.coords(self.player)

        dx = dir_x * step
        dy = dir_y * step

        if x1 + dx < 0:
            dx = -x1
        elif x2 + dx > self.canvas_width:
            dx = self.canvas_width - x2

        if y1 + dy < 0:
            dy = -y1
        elif y2 + dy > self.canvas_height:
            dy = self.canvas_height - y2

        self.canvas.move(self.player, dx, dy)
        self.update_status()

    def reset_player(self, event=None):
        self.canvas.coords(
            self.player,
            self.start_x,
            self.start_y,
            self.start_x + self.player_size,
            self.start_y + self.player_size
        )
        self.update_status()

    def update_status(self):
        x1, y1, _, _ = self.canvas.coords(self.player)
        speed_mode = "Sprint (Shift)" if self.shift_pressed else "Normal"
        self.status_label.config(text=f"Position: ({int(x1)}, {int(y1)}) | Speed: {speed_mode} | Arrows: Move | R: Reset")


if __name__ == "__main__":
    root = tk.Tk()
    app = KeyboardControlledPlayer(root)
    root.mainloop()
