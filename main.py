from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
def login():
    if usernameentry.get()=="" or passwordentry.get()=="":
        # create a custom (larger) error dialog
        err = Toplevel(window)
        err.title("Error")
        err.geometry("400x180")  # set desired size (width x height)
        err.resizable(False, False)
        Label(err, text="Please fill all the details", font=("timesnewroman", 14)).pack(expand=True, padx=20, pady=20)
        Button(err, text="OK", width=10, command=err.destroy).pack(pady=(0,15))
        err.transient(window)
        err.grab_set()
        window.wait_window(err)
    elif usernameentry.get()=="admin" and passwordentry.get()=="admin123":
        messagebox.showinfo("Login Successful", "Welcome!")
        window.destroy()
        import sms
    else:
        print("Invalid Username or Password")
        err = Toplevel(window)
        err.title("Error")
        err.geometry("400x180")  # set desired size (width x height)
        err.resizable(False, False)
        Label(err, text="Invalid Username or Password", font=("timesnewroman", 14)).pack(expand=True, padx=20, pady=20)
        Button(err, text="OK", width=10, command=err.destroy).pack(pady=(0,15))
        err.transient(window)
        err.grab_set()
        window.wait_window(err)
window=Tk()
window.geometry("1200x1200")
window.title("Login Page - Student Management System")

window.resizable(False,False)
img=ImageTk.PhotoImage(file="imagebg.jpg")
bglabel=Label(window,image=img)
bglabel.place(x=0,y=0)
loginframe=Frame(window)
loginframe.place(x=400,y=200)
logoimage=PhotoImage(file="logo copy.png")
logolabel=Label(loginframe,image=logoimage,border=0)
logolabel.grid(row=0,column=0,columnspan=2,pady=20,padx=20)
usernamelabel=Label(loginframe,text="Username:",font=("timesnewroman",18,"bold"))
usernamelabel.grid(row=1,column=0,sticky="w",padx=15,pady=20)
usernameentry=Entry(loginframe,font=("timesnewroman",18),bd=4)
usernameentry.grid(row=1,column=1)
passwordlabel=Label(loginframe,text="Password:",font=("timesnewroman",18,"bold"))
passwordlabel.grid(row=2,column=0,sticky="w",pady=20,padx=15)
passwordentry=Entry(loginframe,font=("timesnewroman",18),bd=4,show="*")
passwordentry.grid(row=2,column=1)
loginbutton=Button(loginframe,text="Login",font=("timesnewroman",18),bg
="cornflowerblue",fg="white",bd=3,width=8,cursor="hand2",command=login)
loginbutton.grid(row=3,column=0,columnspan=2,pady=10,padx=20)
window.mainloop()