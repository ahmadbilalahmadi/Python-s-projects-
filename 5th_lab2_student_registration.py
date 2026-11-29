import tkinter as tk

def save_data():
    print("--- Student Registration Details ---")
    print("Student ID :", student_id.get())
    print("Name       :", student_name.get())
    print("Department :", department.get())
    print("Semester   :", semester.get())
    print("------------------------------------\n")

def clear_form():
    student_id.delete(0, tk.END)
    student_name.delete(0, tk.END)
    department.delete(0, tk.END)
    semester.delete(0, tk.END)

root = tk.Tk()
root.title("Student Registration")

form = tk.Frame(root, padx=20, pady=20)
form.pack(fill="both", expand=True)

tk.Label(form, text="Student ID:").grid(row=0, column=0, sticky="e")
student_id = tk.Entry(form, width=25)
student_id.grid(row=0, column=1, padx=8, pady=8)

tk.Label(form, text="Name:").grid(row=1, column=0, sticky="e")
student_name = tk.Entry(form, width=25)
student_name.grid(row=1, column=1, padx=8, pady=8)

tk.Label(form, text="Department:").grid(row=2, column=0, sticky="e")
department = tk.Entry(form, width=25)
department.grid(row=2, column=1, padx=8, pady=8)

tk.Label(form, text="Semester:").grid(row=3, column=0, sticky="e")
semester = tk.Entry(form, width=25)
semester.grid(row=3, column=1, padx=8, pady=8)

btn_frame = tk.Frame(form)
btn_frame.grid(row=4, column=0, columnspan=2, pady=15)

save_btn = tk.Button(btn_frame, text="Save", width=10, command=save_data)
save_btn.pack(side="left", padx=5)

clear_btn = tk.Button(btn_frame, text="Clear", width=10, command=clear_form)
clear_btn.pack(side="left", padx=5)

root.mainloop()
