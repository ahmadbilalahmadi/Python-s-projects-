import os
import tkinter as tk
from tkinter import simpledialog


class ImageProfileCardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Profile Card")
        self.root.geometry("360x420")
        self.root.configure(bg="#dfe6e9")

        self.create_widgets()

    def load_avatar(self):
        if os.path.exists("profile.png"):
            return tk.PhotoImage(file="profile.png")

        img = tk.PhotoImage(width=100, height=100)
        img.put("#0984e3", to=(0, 0, 100, 100))
        img.put("#74b9ff", to=(10, 10, 90, 90))
        img.put("#ffffff", to=(38, 24, 62, 48))
        img.put("#ffffff", to=(26, 56, 74, 86))
        return img

    def create_widgets(self):
        card_frame = tk.Frame(
            self.root,
            bg="white",
            bd=2,
            relief="groove",
            padx=25,
            pady=25,
        )
        card_frame.pack(expand=True, padx=20, pady=20)

        self.avatar_image = self.load_avatar()
        avatar_label = tk.Label(card_frame, image=self.avatar_image, bg="white")
        avatar_label.pack(pady=(0, 15))

        self.name_var = tk.StringVar(value="Ahmad Karimi")
        self.dept_var = tk.StringVar(value="Software Engineering")
        self.email_var = tk.StringVar(value="ahmad.karimi@university.edu")

        tk.Label(
            card_frame,
            textvariable=self.name_var,
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#2d3436",
        ).pack(pady=(0, 4))

        tk.Label(
            card_frame,
            textvariable=self.dept_var,
            font=("Arial", 11),
            bg="white",
            fg="#636e72",
        ).pack(pady=(0, 4))

        tk.Label(
            card_frame,
            textvariable=self.email_var,
            font=("Arial", 10, "italic"),
            bg="white",
            fg="#0984e3",
        ).pack(pady=(0, 20))

        btn_frame = tk.Frame(card_frame, bg="white")
        btn_frame.pack()

        edit_btn = tk.Button(
            btn_frame,
            text="Edit",
            width=10,
            bg="#0984e3",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.edit_profile,
        )
        edit_btn.pack(side="left", padx=6)

        close_btn = tk.Button(
            btn_frame,
            text="Close",
            width=10,
            bg="#d63031",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.root.destroy,
        )
        close_btn.pack(side="left", padx=6)

    def edit_profile(self):
        new_name = simpledialog.askstring("Edit Profile", "Enter Full Name:", initialvalue=self.name_var.get())
        if new_name:
            self.name_var.set(new_name)

        new_dept = simpledialog.askstring("Edit Profile", "Enter Department:", initialvalue=self.dept_var.get())
        if new_dept:
            self.dept_var.set(new_dept)

        new_email = simpledialog.askstring("Edit Profile", "Enter Email:", initialvalue=self.email_var.get())
        if new_email:
            self.email_var.set(new_email)


if __name__ == "__main__":
    root = tk.Tk()
    app = ImageProfileCardApp(root)
    root.mainloop()
