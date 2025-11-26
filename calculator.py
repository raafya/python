from tkinter import *
window=Tk()
window.title("Calculator")
window.geometry("400x400") 

# a=StringVar()
# def calc(num):
#     global n
#     n=en1.get()
#     n=n+str(num)
#     a.set(n)
a=StringVar()
def calc(num):
    global current
    current=a.get()
    num_str=str(num)
    if num_str in "+-*/%":
        if current and current[-1] in "+-*/%":
            a.set(current[:-1]+num_str)
        else:
            a.set(current+num_str)
    else:
        if num_str.isdigit() and (current=="0" or current==" "):
            a.set(num_str)
        else:
            a.set(current+num_str)

def eql():
    global result
    expression=a.get()
    result=str(eval(expression))
    a.set(result)

def clr():
    a.set(" ")

def backspace():
    current=a.get()
    a.set(current[:-1])

en1=Entry(window,width=25,textvariable=a)
en1.place(x=30,y=20)

btn1=Button(window,text=7,bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:calc(7))
btn1.place(x=30,y=50)

btn2=Button(window,text=8,bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:calc(8))
btn2.place(x=70,y=50)

btn3=Button(window,text=9,bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:calc(9))
btn3.place(x=110,y=50)

btn4=Button(window,text=4,bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:calc(4))
btn4.place(x=30,y=100)

btn5=Button(window,text=5,bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:calc(5))
btn5.place(x=70,y=100)

btn6=Button(window,text=6,bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:calc(6))
btn6.place(x=110,y=100)

btn7=Button(window,text=1,bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:calc(1))
btn7.place(x=30,y=150)

btn8=Button(window,text=2,bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:calc(2))
btn8.place(x=70,y=150)

btn9=Button(window,text=3,bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:calc(3))
btn9.place(x=110,y=150)

btn12=Button(window,text="%",bg='grey',padx=9,pady=10.5,borderwidth=4,command=lambda:calc("%"))
btn12.place(x=30,y=200)

btn10=Button(window,text=0,bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:calc(0))
btn10.place(x=70,y=200)

btn11=Button(window,text=".",bg='grey',padx=10.5,pady=10,borderwidth=5,command=lambda:calc("."))
btn11.place(x=110,y=200)

btn13=Button(window,text="+",bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:calc("+"))
btn13.place(x=160,y=50)

btn14=Button(window,text="-",bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:calc("-"))
btn14.place(x=160,y=100)

btn15=Button(window,text="x",bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:calc("*"))
btn15.place(x=160,y=150)

btn16=Button(window,text="/",bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:calc("/"))
btn16.place(x=160,y=200)

btn17=Button(window,text="C",bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:clr())
btn17.place(x=160,y=250)

btn18=Button(window,text="BSpace",bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:backspace())
btn18.place(x=75,y=250)

btn19=Button(window,text="=",bg='grey',padx=10,pady=10,borderwidth=5,command=lambda:eql())
btn19.place(x=30,y=250)
window.mainloop()