from tkinter import *
from tkinter import messagebox
window=Tk()
window.title("FIRST")
window.geometry("500x500")

lb1=Label(window,text="Name")
lb1.grid(row=0,column=0)

en1=Entry(window)
en1.grid(row=0,column=1)

lb2=Label(window,text="Age")
lb2.grid(row=1,column=0)

en2=Entry(window)
en2.grid(row=1,column=1)

def hello():
    print("okk")
    messagebox.showinfo("login","login successful")

btn1=Button(window,text="click me",font=("Arial",16,"bold"),bg="blue",fg="white",padx=20,pady=10,borderwidth=5,relief="raised",activebackground="lightblue",activeforeground="red",cursor="hand2",command=hello)
btn1.grid(row=2,column=2)
window.mainloop()

