import json
import tkinter as tk
from tkinter import messagebox

FILE = "students.json"
students = {}

# classes
class Student:
    def __init__(self, sid, name, age, course):
        self.sid = sid
        self.name = name
        self.age = age
        self.course = course
    def info(self):
        return self.sid + "  " + self.name + "  " + str(self.age) + "  " + self.course

class Undergrad(Student):
    def __init__(self, sid, name, age, course, year):
        super().__init__(sid, name, age, course)
        self.year = year
    def info(self):
        return super().info() + "  Year " + self.year

class Postgrad(Student):
    def __init__(self, sid, name, age, course, topic):
        super().__init__(sid, name, age, course)
        self.topic = topic
    def info(self):
        return super().info() + "  " + self.topic

# file functions
def save():
    out = []
    for s in students.values():
        d = {"id": s.sid, "name": s.name, "age": s.age, "course": s.course}
        if type(s) == Undergrad:
            d["t"] = "UG"
            d["year"] = s.year
        else:
            d["t"] = "PG"
            d["topic"] = s.topic
        out.append(d)
    json.dump(out, open(FILE, "w"))

def load():
    try:
        data = json.load(open(FILE))
        for r in data:
            if r["t"] == "UG":
                students[r["id"]] = Undergrad(r["id"], r["name"], r["age"], r["course"], r["year"])
            else:
                students[r["id"]] = Postgrad(r["id"], r["name"], r["age"], r["course"], r["topic"])
    except:
        pass

# GUI functions
def show():
    lb.delete(0, tk.END)
    for s in students.values():
        lb.insert(tk.END, s.info())

def clear():
    e_id.delete(0, tk.END)
    e_name.delete(0, tk.END)
    e_age.delete(0, tk.END)
    e_course.delete(0, tk.END)
    e_extra.delete(0, tk.END)

def change_type():
    if r.get() == "UG":
        extra_label.config(text="Year:")
    else:
        extra_label.config(text="Topic:")

def add():
    try:
        sid = e_id.get()
        if sid == "" or e_name.get() == "" or e_course.get() == "" or e_extra.get() == "":
            raise ValueError("Please fill all fields")
        try:
            age = int(e_age.get())
        except ValueError:
            raise ValueError("Age must be a number")
        if age < 1 or age > 120:
            raise ValueError("Age must be between 1 and 120")
        if sid in students:
            raise ValueError("ID already exists")
        if r.get() == "UG":
            students[sid] = Undergrad(sid, e_name.get(), age, e_course.get(), e_extra.get())
        else:
            students[sid] = Postgrad(sid, e_name.get(), age, e_course.get(), e_extra.get())
        save()
        show()
        clear()
    except ValueError as e:
        messagebox.showerror("Error", str(e))

def update():
    try:
        sid = e_id.get()
        if sid == "" or e_name.get() == "" or e_course.get() == "" or e_extra.get() == "":
            raise ValueError("Please fill all fields")
        try:
            age = int(e_age.get())
        except ValueError:
            raise ValueError("Age must be a number")
        if age < 1 or age > 120:
            raise ValueError("Age must be between 1 and 120")
        if sid not in students:
            raise ValueError("Student not found")
        if r.get() == "UG":
            students[sid] = Undergrad(sid, e_name.get(), age, e_course.get(), e_extra.get())
        else:
            students[sid] = Postgrad(sid, e_name.get(), age, e_course.get(), e_extra.get())
        save()
        show()
        clear()
    except ValueError as e:
        messagebox.showerror("Error", str(e))

def delete():
    try:
        sid = e_id.get()
        if sid == "":
            raise ValueError("Enter a student ID first")
        if sid not in students:
            raise ValueError("Student not found")
        del students[sid]
        save()
        show()
        clear()
    except ValueError as e:
        messagebox.showerror("Error", str(e))

def search():
    keyword = e_search.get().lower()
    lb.delete(0, tk.END)
    for s in students.values():
        if keyword in s.sid.lower() or keyword in s.name.lower():
            lb.insert(tk.END, s.info())

def pick(event):
    sel = lb.curselection()
    if len(sel) == 0:
        return
    sid = lb.get(sel[0]).split("  ")[0]
    if sid in students:
        s = students[sid]
        clear()
        e_id.insert(0, s.sid)
        e_name.insert(0, s.name)
        e_age.insert(0, str(s.age))
        e_course.insert(0, s.course)
        if type(s) == Undergrad:
            r.set("UG")
            extra_label.config(text="Year:")
            e_extra.insert(0, s.year)
        else:
            r.set("PG")
            extra_label.config(text="Topic:")
            e_extra.insert(0, s.topic)

# GUI
root = tk.Tk()
root.title("Student Management System")
root.geometry("420x550")
root.config(bg="white")
tk.Label(root, text="Student Management System", font=("Arial", 13, "bold"), bg="lightblue").pack(fill="x", pady=5)

fm = tk.LabelFrame(root, text="Details", bg="lightgrey", padx=8, pady=8)
fm.pack(fill="x", padx=10, pady=5)

r = tk.StringVar(value="UG")
tk.Label(fm, text="Type:", bg="lightgrey").grid(row=0, column=0, sticky="e", padx=3, pady=2)
tk.Radiobutton(fm, text="UG", variable=r, value="UG", bg="lightgrey", command=change_type).grid(row=0, column=1, sticky="w")
tk.Radiobutton(fm, text="PG", variable=r, value="PG", bg="lightgrey", command=change_type).grid(row=0, column=2, sticky="w")

tk.Label(fm, text="ID:", bg="lightgrey").grid(row=1, column=0, sticky="e", padx=3, pady=2)
e_id = tk.Entry(fm)
e_id.grid(row=1, column=1, columnspan=2, sticky="we", padx=3)
tk.Label(fm, text="Name:", bg="lightgrey").grid(row=2, column=0, sticky="e", padx=3, pady=2)
e_name = tk.Entry(fm)
e_name.grid(row=2, column=1, columnspan=2, sticky="we", padx=3)
tk.Label(fm, text="Age:", bg="lightgrey").grid(row=3, column=0, sticky="e", padx=3, pady=2)
e_age = tk.Entry(fm)
e_age.grid(row=3, column=1, columnspan=2, sticky="we", padx=3)
tk.Label(fm, text="Course:", bg="lightgrey").grid(row=4, column=0, sticky="e", padx=3, pady=2)
e_course = tk.Entry(fm)
e_course.grid(row=4, column=1, columnspan=2, sticky="we", padx=3)
extra_label = tk.Label(fm, text="Year:", bg="lightgrey")
extra_label.grid(row=5, column=0, sticky="e", padx=3, pady=2)
e_extra = tk.Entry(fm)
e_extra.grid(row=5, column=1, columnspan=2, sticky="we", padx=3)

bf = tk.Frame(root, bg="white")
bf.pack(pady=3)
tk.Button(bf, text="Add", width=7, command=add).grid(row=0, column=0, padx=2)
tk.Button(bf, text="Update", width=7, command=update).grid(row=0, column=1, padx=2)
tk.Button(bf, text="Delete", width=7, command=delete).grid(row=0, column=2, padx=2)
tk.Button(bf, text="Clear", width=7, command=clear).grid(row=0, column=3, padx=2)

sf = tk.Frame(root, bg="white")
sf.pack(pady=3)
tk.Label(sf, text="Search:", bg="white").pack(side="left")
e_search = tk.Entry(sf, width=18)
e_search.pack(side="left", padx=3)
tk.Button(sf, text="Go", width=5, command=search).pack(side="left")
tk.Button(sf, text="All", width=5, command=show).pack(side="left", padx=3)

lb = tk.Listbox(root, width=55, height=10)
lb.pack(padx=10, pady=5, fill="both", expand=True)
lb.bind("<<ListboxSelect>>", pick)

load()
show()
root.mainloop()
