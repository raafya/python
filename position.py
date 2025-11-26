#PLACE METHOD

# from tkinter import *
# window=Tk()
# window.title("PLACE")
# window.geometry("500x500")

# lb1=Label(window,text="FIRSTNAME")
# lb1.place(x=30,y=20)

# en1=Entry(window)
# en1.place(x=120,y=20)

# lb2=Label(window,text="LASTNAME")
# lb2.place(x=30,y=60)

# en1=Entry(window)
# en1.place(x=120,y=60)

# lb1=Label(window,text="FIRSTNAME")
# lb1.place(relx=0.5,rely=0.5)

# window.mainloop()
from tkinter import *
window=Tk()
window.title("PLACE")
window.geometry("500x500")

btn1=Button(window,text="LOGIN")
btn1.pack(side=LEFT)
btn1.pack(padx=50,pady=50,ipadx=20,ipady=20)

btn2=Button(window,text="LOGIN",bg='blue')
btn2.pack(padx=10,pady=5,fill='x')

btn2=Button(window,text='LOGIN',bg='blue')
btn2.pack(fill='y',padx=10,pady=5,expand=True)

btn2=Button(window,text='LOGIN',bg='blue')
btn2.pack(side='bottom',fill='x')

window.mainloop()