# import tkinter as tk
# from tkinter import ttk
# root = tk.Tk()
# root.geometry('400x400')

import pprint
# # def OnClicked(event):
#     print("Mouse clicked")
#     print("X:", event.x_root)
#     print("Y:", event.y_root)


# def mouse_event(event):
#     print("Button", event.num)
#     print("Position", event.x,event.y)
# root.bind("<Button-1>", mouse
# _event)
# root.bind("<Button-3>", mouse_event)


# status = tk.Label(root, text="File")
# status.pack()
# list_box = tk.Listbox(root)
# list_box.insert(tk.END, "ahmad")
# list_box.insert(tk.END, "bilal")
# list_box.insert(tk.END, "ahmadi")
# list_box.pack()

# def open_item(event):
#     status.config(text="file opened")
# list_box.bind("<Double-Button-1>",open_item)




# canvas = tk.Canvas(root)
# canvas.pack()
# position = tk.Label(root)
# position.pack()
# def track_mouse(event):
#     position.config(text=f"X: {event.x} Y: {event.y}")
# root.bind("<Motion>", track_mouse)

# button = tk.Button(root, text="Bilal")
# button.pack()
# def on_enter(event):
#     button.config(relief="groove")
# def on_leave(event):
#     button.config(relief="flat")
# button.bind("<Enter>", on_enter)
# button.bind("<Leave>", on_leave)





# lable = tk.Label(root, text="Move me", bg="Yellow")
# lable.place(x=50, y=50)
# def drag(event):
#     lable.place(x=event.x_root - root.winfo_rootx(), y=event.y_root - root.winfo_rooty())
#
# lable.bind("<B1-Motion>", drag)



# button = tk.Button(root, text="Move me")
# button.place(x=50,y=50)

# def drag(event):
#     button.place(x=event.x_root - root.winfo_rootx(), y=event.y_root - root.winfo_rooty())
# button.bind("<B1-Motion>", drag)




# def key_pressed(event):
#     print("keysym:", event.keysym)
#     print("char:", repr(event.char))
#     print("keycode:", event.keycode)
# root.bind("<KeyPress>", key_pressed)
#


############################################################################
#########       DATABASE CONNECTION START       ############################



import sqlite3
conn = sqlite3.connect("example.db")
print("connected!")
conn.execute("DROP TABLE IF EXISTS students")
conn.execute("CREATE TABLE  IF NOT EXISTS students(name TEXT NOT NULL,email TEXT NOT NULL UNIQUE,department TEXT NOT NULL,semester INT NOT NULL)")
students = [
    ("Ali", "ali@example.com", "SE", 3),
    ("Sara", "sara@example.com", "IT", 2),
    ("Omid", "omid@example.com", "IS", 4)
]

conn.executemany("insert into students values (?,?,?,?)",students)
rows = conn.execute("SELECT * FROM students").fetchmany()
for row in rows:
    print(row)
conn.commit()