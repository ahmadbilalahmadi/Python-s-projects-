import tkinter as tk


class MouseDrawingPad:
    def __init__(self, root):
        self.root = root
        self.root.title("Mouse Drawing Pad")
        self.root.resizable(False, False)

        self.brush_size = tk.IntVar(value=4)

        top_bar = tk.Frame(self.root, bg="#f1f5f9", padx=12, pady=8)
        top_bar.pack(fill="x")

        tk.Label(top_bar, text="Brush Size:", bg="#f1f5f9", font=("Segoe UI", 10)).pack(side="left")
        tk.Button(top_bar, text="-", width=3, command=self.decrease_brush).pack(side="left", padx=(6, 2))
        tk.Label(top_bar, textvariable=self.brush_size, width=3, bg="white", relief="solid", bd=1).pack(side="left")
        tk.Button(top_bar, text="+", width=3, command=self.increase_brush).pack(side="left", padx=(2, 12))

        tk.Button(top_bar, text="Clear Canvas", bg="#ef4444", fg="white", relief="flat", padx=10, command=self.clear_canvas).pack(side="right")

        self.canvas = tk.Canvas(self.root, width=600, height=400, bg="white", cursor="crosshair")
        self.canvas.pack(padx=12, pady=8)

        self.status_label = tk.Label(self.root, text="Coordinates: (0, 0) | Left-drag: Draw | Right-drag: Erase", bg="#e2e8f0", anchor="w", padx=12, pady=5)
        self.status_label.pack(fill="x")

        self.canvas.bind("<B1-Motion>", self.draw)
        self.canvas.bind("<Button-1>", self.draw)
        self.canvas.bind("<B3-Motion>", self.erase)
        self.canvas.bind("<Button-3>", self.erase)
        self.canvas.bind("<Motion>", self.update_coords)

    def update_coords(self, event):
        self.status_label.config(text=f"Coordinates: ({event.x}, {event.y}) | Left-drag: Draw | Right-drag: Erase")

    def draw(self, event):
        self.update_coords(event)
        r = self.brush_size.get()
        self.canvas.create_oval(
            event.x - r,
            event.y - r,
            event.x + r,
            event.y + r,
            fill="black",
            outline=""
        )

    def erase(self, event):
        self.update_coords(event)
        r = self.brush_size.get() + 6
        overlapping = self.canvas.find_overlapping(
            event.x - r,
            event.y - r,
            event.x + r,
            event.y + r
        )
        for item in overlapping:
            self.canvas.delete(item)

    def increase_brush(self):
        if self.brush_size.get() < 30:
            self.brush_size.set(self.brush_size.get() + 1)

    def decrease_brush(self):
        if self.brush_size.get() > 1:
            self.brush_size.set(self.brush_size.get() - 1)

    def clear_canvas(self):
        self.canvas.delete("all")


if __name__ == "__main__":
    root = tk.Tk()
    app = MouseDrawingPad(root)
    root.mainloop()
