from tkinter import *
from datetime import date

window=Tk()
window.title("Getting started with widgets")
window.geometry("400x300")
l1=Label(text="Welcome to my aplication",fg="white",bg="blue",width=300,height=1)
l2=Label(text="Enter your name",fg="blue",bg="pink")
t1=Entry()
t2=Text(height=3)
def display():
    name=t1.get()
    global Message
    message=("welcome to the aplication\n Todays date is:")
    great="Hello"+name+"\n"
    t2.insert(END, great)
    t2.insert(END, message)
    t2.insert(END, date.today())
t2=Text(height=3)
b1=Button(text="click me",command=display,bg="purple",fg="red")
l1.pack()
l2.pack()
t1.pack()
b1.pack()
t2.pack()
window.mainloop() 
