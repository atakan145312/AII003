import tkinter as tk
from tkinter import messagebox

class Student:
    def __init__(self, student_id, name, department, gpa):
        self.student_id = student_id
        self.name = name
        self.department = department
        self.gpa = float(gpa)

    def get_info(self):
        return f"{self.student_id} - {self.name} ({self.department}) - GPA: {self.gpa}"

def add_student():
    s_id = id_entry.get()
    name = name_entry.get()
    department = department_entry.get()
    gpa = gpa_entry.get()
    if s_id == "" or name == "" or department == "" or gpa == "":
        messagebox.showwarning("Error", "Please fill all fields")
        return
    try:
        s = Student(s_id, name, department, gpa)
        listbox.insert(tk.END, s.get_info())
        id_entry.delete(0, tk.END)
        name_entry.delete(0, tk.END)
        department_entry.delete(0, tk.END)
        gpa_entry.delete(0, tk.END)
    except ValueError:
        messagebox.showerror("Error", "GPA must be a number")

root = tk.Tk()
root.title("Student GUI")
root.geometry("350x350")

tk.Label(root, text="Student ID").pack()
id_entry = tk.Entry(root)
id_entry.pack()

tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Department").pack()
department_entry = tk.Entry(root)
department_entry.pack()

tk.Label(root, text="GPA").pack()
gpa_entry = tk.Entry(root)
gpa_entry.pack()

tk.Button(root, text="Add Student", command=add_student).pack(pady=10)

listbox = tk.Listbox(root, width=45, height=8)
listbox.pack()

root.mainloop()