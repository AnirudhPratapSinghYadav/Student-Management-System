from tkinter import *
from tkinter import ttk, messagebox
from datetime import datetime
import os
import pymysql

# ---------- GLOBAL VARIABLES ----------
con = None
cur = None

# ---------- DATABASE CONNECTION ----------
def connect_db():
    global con, cur

    connectWindow = Toplevel()
    connectWindow.title("Database Connection")
    connectWindow.geometry("600x350+500+200")
    connectWindow.resizable(False, False)

    Label(connectWindow, text="Host Name:", font=("timesnewroman", 18, "bold")).grid(
        row=0, column=0, padx=20, pady=20, sticky="w"
    )
    hostnameEntry = Entry(connectWindow, font=("timesnewroman", 18), bd=4)
    hostnameEntry.grid(row=0, column=1, padx=20, pady=20)

    Label(connectWindow, text="User Name:", font=("timesnewroman", 18, "bold")).grid(
        row=1, column=0, padx=20, pady=20, sticky="w"
    )
    usernameEntry = Entry(connectWindow, font=("timesnewroman", 18), bd=4)
    usernameEntry.grid(row=1, column=1, padx=20, pady=20)

    Label(connectWindow, text="Password:", font=("timesnewroman", 18, "bold")).grid(
        row=2, column=0, padx=20, pady=20, sticky="w"
    )
    passwordEntry = Entry(connectWindow, font=("timesnewroman", 18), bd=4, show="*")
    passwordEntry.grid(row=2, column=1, padx=20, pady=20)

    def do_connect():
        global con, cur  # <-- ensure global reference

        host = hostnameEntry.get().strip()
        user = usernameEntry.get().strip()
        pwd = passwordEntry.get().strip()

        if not host or not user:
            messagebox.showwarning("Missing Fields", "Please enter hostname and username.")
            return

        try:
            con = pymysql.connect(host=host, user=user, password=pwd)
            cur = con.cursor()

            cur.execute("CREATE DATABASE IF NOT EXISTS studentmanagementsystem")
            cur.execute("USE studentmanagementsystem")
            cur.execute("""
                CREATE TABLE IF NOT EXISTS student (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(50),
                    mobile VARCHAR(15),
                    email VARCHAR(50)
                )
            """)
            con.commit()

            messagebox.showinfo("Connection Success", f"Connected successfully to MySQL host: {host}")
            cur.execute("USE studentmanagementsystem")
            connectWindow.destroy()

        except Exception as e:
            con=None
            cur=None    
            messagebox.showerror("Connection Failed", f"Could not connect:\n{e}")

    Button(connectWindow, text="Connect", font=("timesnewroman", 18, "bold"),
           bg="green", fg="white", bd=4, command=do_connect).grid(
           row=3, column=0, columnspan=2, pady=20)

# ---------- CLOCK ----------
def clock():
    now = datetime.now()
    datetimelabel.config(text=now.strftime("Date: %d-%m-%Y \nTime: %H:%M:%S"))
    datetimelabel.after(1000, clock)

# ---------- MAIN WINDOW ----------
root = Tk()
root.geometry("1174x700+110+50")
root.title("Student Management System")
root.resizable(False, False)

datetimelabel = Label(root, text="Welcome to Student Management System",
                      font=("timesnewroman", 14, "bold"), fg="darkblue")
datetimelabel.pack(side=TOP, anchor="w", padx=10, pady=6)
clock()

# ---------- SLIDER ----------
s = "Welcome to Student Management System"
count, text = 0, ""
sliderlabel = Label(root, text="", font=("timesnewroman", 20, "italic", "bold"), fg="red")
sliderlabel.pack(pady=(0, 8))

def slider():
    global count, text, s
    if count < len(s):
        text += s[count]
        sliderlabel.config(text=text)
        count += 1
        sliderlabel.after(100, slider)
    else:
        sliderlabel.after(500, reset_slider)

def reset_slider():
    global count, text
    count, text = 0, ""
    sliderlabel.config(text="")
    slider()

slider()

# ---------- LAYOUT ----------
main_frame = Frame(root)
main_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)

# ---------- LEFT PANEL ----------
left_frame = Frame(main_frame, width=260, bg="#f0f0f0", relief=RIDGE, bd=2)
left_frame.pack(side=LEFT, fill=Y)
left_frame.pack_propagate(False)

# ---------- LOGO ----------
try:
    from PIL import Image, ImageTk
    script_dir = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
    logo_path = os.path.join(script_dir, "students.png")
    if os.path.exists(logo_path):
        img = Image.open(logo_path)
        img = img.resize((180, 120), Image.Resampling.LANCZOS)
        logo_img = ImageTk.PhotoImage(img)
        logo_label = Label(left_frame, image=logo_img, bg="#f0f0f0")
        logo_label.image = logo_img
        logo_label.pack(pady=10)
    else:
        Label(left_frame, text="LOGO", font=("Arial", 18, "bold"),
              bg="#d0d0d0", width=18, height=6).pack(pady=10)
except Exception:
    Label(left_frame, text="LOGO", font=("Arial", 18, "bold"),
          bg="#d0d0d0", width=18, height=6).pack(pady=10)

# ---------- STUDENT FUNCTIONS ----------
def add_student():
    if con is None or cur is None:
        messagebox.showerror("Error", "Please connect to the database first!")
        return

    addWin = Toplevel(root)
    addWin.title("Add Student")
    addWin.geometry("400x400+600+200")
    addWin.resizable(False, False)

    Label(addWin, text="Name:", font=("timesnewroman", 14)).pack(pady=10)
    name_entry = Entry(addWin, font=("timesnewroman", 14))
    name_entry.pack()

    Label(addWin, text="Mobile:", font=("timesnewroman", 14)).pack(pady=10)
    mobile_entry = Entry(addWin, font=("timesnewroman", 14))
    mobile_entry.pack()

    Label(addWin, text="Email:", font=("timesnewroman", 14)).pack(pady=10)
    email_entry = Entry(addWin, font=("timesnewroman", 14))
    email_entry.pack()

    def save_student():
        name = name_entry.get().strip()
        mobile = mobile_entry.get().strip()
        email = email_entry.get().strip()

        if not name or not mobile or not email:
            messagebox.showwarning("Missing Info", "Please fill all fields.")
            return

        try:
            cur.execute("USE studentmanagementsystem")
            cur.execute("INSERT INTO student (name, mobile, email) VALUES (%s, %s, %s)", 
                        (name, mobile, email))
            con.commit()
            messagebox.showinfo("Success", "Student added successfully!")
            addWin.destroy()
            show_students()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add student:\n{e}")

    Button(addWin, text="Save", bg="green", fg="white",
           font=("timesnewroman", 14, "bold"), command=save_student).pack(pady=20)

def show_students():
    if con is None:
        messagebox.showerror("Error", "Please connect to the database first!")
        return
    try:
        tree.delete(*tree.get_children())
        cur.execute("USE studentmanagementsystem")
        cur.execute("SELECT * FROM student")
        for row in cur.fetchall():
            tree.insert("", END, values=row)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to fetch data:\n{e}")

def delete_student():
    if con is None:
        messagebox.showerror("Error", "Please connect to the database first!")
        return
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Delete", "Select a student to delete")
        return
    confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete selected student(s)?")
    if confirm:
        for iid in selected:
            sid = tree.item(iid)['values'][0]
            cur.execute("DELETE FROM student WHERE id=%s", (sid,))
            con.commit()
            tree.delete(iid)
        messagebox.showinfo("Deleted", "Student(s) deleted successfully!")

def search_student():
    if con is None:
        messagebox.showerror("Error", "Please connect to the database first!")
        return

    searchWin = Toplevel(root)
    searchWin.title("Search Student")
    searchWin.geometry("400x250+600+250")

    Label(searchWin, text="Enter ID to Search:", font=("timesnewroman", 14)).pack(pady=20)
    id_entry = Entry(searchWin, font=("timesnewroman", 14))
    id_entry.pack()

    def do_search():
        try:
            cur.execute("USE studentmanagementsystem")
            cur.execute("SELECT * FROM student WHERE id=%s", (id_entry.get(),))
            result = cur.fetchone()
            if result:
                messagebox.showinfo("Student Found", f"ID: {result[0]}\nName: {result[1]}\nMobile: {result[2]}\nEmail: {result[3]}")
            else:
                messagebox.showinfo("Not Found", "No student found with that ID.")
        except Exception as e:
            messagebox.showerror("Error", f"Search failed:\n{e}")

    Button(searchWin, text="Search", bg="blue", fg="white",
           font=("timesnewroman", 14, "bold"), command=do_search).pack(pady=20)

def update_student():
    if con is None:
        messagebox.showerror("Error", "Please connect to the database first!")
        return

    updateWin = Toplevel(root)
    updateWin.title("Update Student")
    updateWin.geometry("400x400+600+200")

    Label(updateWin, text="Enter ID to Update:", font=("timesnewroman", 14)).pack(pady=10)
    id_entry = Entry(updateWin, font=("timesnewroman", 14))
    id_entry.pack()

    Label(updateWin, text="New Name:", font=("timesnewroman", 14)).pack(pady=10)
    name_entry = Entry(updateWin, font=("timesnewroman", 14))
    name_entry.pack()

    Label(updateWin, text="New Mobile:", font=("timesnewroman", 14)).pack(pady=10)
    mobile_entry = Entry(updateWin, font=("timesnewroman", 14))
    mobile_entry.pack()

    Label(updateWin, text="New Email:", font=("timesnewroman", 14)).pack(pady=10)
    email_entry = Entry(updateWin, font=("timesnewroman", 14))
    email_entry.pack()

    def do_update():
        try:
            cur.execute("USE studentmanagementsystem")
            cur.execute("UPDATE student SET name=%s, mobile=%s, email=%s WHERE id=%s",
                        (name_entry.get(), mobile_entry.get(), email_entry.get(), id_entry.get()))
            con.commit()
            if cur.rowcount > 0:
                messagebox.showinfo("Success", "Student updated successfully!")
                updateWin.destroy()
                show_students()
            else:
                messagebox.showinfo("Not Found", "No student found with that ID.")
        except Exception as e:
            messagebox.showerror("Error", f"Update failed:\n{e}")

    Button(updateWin, text="Update", bg="orange", fg="white",
           font=("timesnewroman", 14, "bold"), command=do_update).pack(pady=20)

def on_exit():
    if con:
        con.close()
    root.destroy()

# ---------- LEFT BUTTONS ----------
def make_button(text, cmd):
    return Button(left_frame, text=text, width=22, font=("Arial", 11),
                  bd=3, relief=RAISED, command=cmd)

make_button("Add Student", add_student).pack(padx=10, pady=6)
make_button("Search Student", search_student).pack(padx=10, pady=6)
make_button("Delete Student", delete_student).pack(padx=10, pady=6)
make_button("Update Student", update_student).pack(padx=10, pady=6)
make_button("Show Students", show_students).pack(padx=10, pady=6)
make_button("Exit", on_exit).pack(padx=10, pady=6)

# ---------- RIGHT PANEL ----------
right_frame = Frame(main_frame, bd=2, relief=RIDGE)
right_frame.pack(side=RIGHT, fill=BOTH, expand=True)

top_right = Frame(right_frame)
top_right.pack(fill=X, pady=6, padx=6)
Button(top_right, text="Connect DB", width=22, command=connect_db).pack(side=RIGHT)

# ---------- TABLE ----------
table_frame = Frame(right_frame)
table_frame.pack(fill=BOTH, expand=True, padx=6, pady=6)

cols = ("id", "name", "mobile", "email")
tree = ttk.Treeview(table_frame, columns=cols, show="headings")
for c in cols:
    tree.heading(c, text=c.title())
    tree.column(c, anchor=CENTER, width=140 if c == "name" else 100)

vsb = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=vsb.set)
vsb.pack(side=RIGHT, fill=Y)
tree.pack(fill=BOTH, expand=True)

root.mainloop()
