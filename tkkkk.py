import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import mysql.connector

root=tk.Tk()
root.configure(highlightbackground="black",highlightthickness=2)
root.geometry("500x500")
try:
  conn=mysql.connector.connect(
    host="localhost",
    user="root",
    database="tkinter_registration",
    password="Vamc@2219",
    port="3306",
  )
  curr=conn.cursor()
except Exception as e:
  print(e)
  messagebox.showerror("error","f{e}")

root.title("Login and registration system")
tk.Label(root,text="Register Here",font=("Ariel",14)).pack()
reg_frame=tk.Frame(root,bd=2,relief="solid",padx=50,pady=20)
reg_frame.pack()
def register():
  First_name=entry1.get()
  Last_name=entry2.get()
  User_name=entry3.get()
  Password=entry4.get()
  if First_name and Last_name and User_name and Password:
    curr.execute("select User_name from registered_details where User_name=%s",(User_name,))
    result=curr.fetchone()
    if result:
      messagebox.showerror("Error",f"{User_name} already exists")
    else:
      curr.execute('''insert into registered_details(First_name,Last_name,User_name,Password)values(%s,%s,%s,%s)''',(First_name,Last_name,User_name,Password))
      conn.commit()
      messagebox.showinfo("Info","Registered Successfully. You can Login Now")
      entry1.delete(0,tk.END)
      entry2.delete(0,tk.END)
      entry3.delete(0,tk.END)
      entry4.delete(0,tk.END)
  else:
    messagebox.showerror("Error","Enter all essential fields")


  
def login_window():
  def log_in():
    User_n=entry5.get()
    psswrd=entry6.get()
    if User_n and psswrd:
      curr.execute("select User_name,password from registered_details where User_name=%s and Password=%s",(User_n,psswrd))
      res=curr.fetchone()
      if res:
        messagebox.showinfo("Info","Logged in successfully")
      else:
        messagebox.showerror("Error","Invalid User_name or Password")
      entry5.delete(0,tk.END)
      entry6.delete(0,tk.END)
      new_window.destroy()
    else:
      messagebox.showerror("Error","Enter all essential fields")
      new_window.destroy()
  
  new_window=tk.Toplevel()
  new_window.title("login")
  new_window.geometry("500x500")
  tk.Label(new_window,text="Log In",font=("Ariel",14)).pack()
  log_frame=tk.Frame(new_window,bd=2,relief="solid",padx=20,pady=20)
  log_frame.pack()
  tk.Label(log_frame,text="User_name:",font=("Ariel",12)).grid(row=0,column=2)
  entry5=tk.Entry(log_frame)
  entry5.grid(row=0,column=3)
  tk.Label(log_frame,text="Password:",font=("Ariel",12)).grid(row=1,column=2,pady=20)
  entry6=tk.Entry(log_frame)
  entry6.grid(row=1,column=3)
  tk.Button(log_frame,text="Login",command=log_in,padx=20,pady=10).grid(row=2,column=2)


tk.Label(reg_frame,text="First_name:",font=("Ariel",12)).grid(row=0,column=2)
entry1=tk.Entry(reg_frame)
entry1.grid(row=0,column=3)
tk.Label(reg_frame,text="Last_name:",font=("Ariel",12)).grid(row=1,column=2,pady=20)
entry2=tk.Entry(reg_frame)
entry2.grid(row=1,column=3)
tk.Label(reg_frame,text="User_name:",font=("Ariel",12)).grid(row=2,column=2)
entry3=tk.Entry(reg_frame)
entry3.grid(row=2,column=3)
tk.Label(reg_frame,text="Password:",font=("Ariel",12)).grid(row=3,column=2,pady=20)
entry4=tk.Entry(reg_frame)
entry4.grid(row=3,column=3)
tk.Button(reg_frame,text="Register",command=register,padx=20,pady=10).grid(row=4,column=2)
tk.Label(root,text="Already Have an account?,Login By click the Button Below",font=("Ariel",10)).pack()
tk.Button(root,text="Login",command=login_window,padx=20,pady=10).pack()







root.mainloop()

