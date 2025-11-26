from tkinter import *
from tkinter.scrolledtext import ScrolledText
window=Tk()
window.title("LOGIN")
window.geometry("500x500")

lb1=Label(window,text="Name")
lb1.grid(row=0,column=0)

en1=Entry(window)
en1.grid(row=0,column=1)

lb2=Label(window,text="Age")
lb2.grid(row=1,column=0)

en2=Entry(window)
en2.grid(row=1,column=1)

lb3=Label(window,text="Email")
lb3.grid(row=2,column=0)

en3=Entry(window)
en3.grid(row=2,column=1)

lb4=Label(window,text="Phoneno")
lb4.grid(row=3,column=0)

en4=Entry(window)
en4.grid(row=3,column=1)

lb5=Label(window,text="Username")
lb5.grid(row=4,column=0)

en5=Entry(window)
en5.grid(row=4,column=1)

lb6=Label(window,text="Password")
lb6.grid(row=5,column=0)

en6=Entry(window)
en6.grid(row=5,column=1)

lb7=Label(window,text="Address")
lb7.grid(row=6,column=0)

sc=ScrolledText(window,width=20,height=5)
sc.grid(row=6,column=1)

lb8=Label(window,text="Qualification")
lb8.grid(row=7,column=0)
lst1=Listbox(window)
lst1.grid(row=7,column=1)
lst1.insert(1,"SSLC")
lst1.insert(2,"+2")
lst1.insert(3,"UG")
lst1.insert(4,"PG")
lst1.insert(5,"Other")


btn=Button(window,text="Register")
btn.grid(row=8,column=2)

window.mainloop()