from tkinter import *
from datetime import date

window = Tk()
window.title("Getting Started with Widgets")
window.geometry("400x300")


lbl =Label(text="Hey!", fg="white",bg="#072F5F", height=1,width=300)
name_lbl =Label(text="Full Name", bg="#1BA8B5")
name_entry =Entry()

def display():
    name =name_entry.get()
    global message
    message = "Welcome to the application! \nToday's date is: "
    greet ="Hi " + name +"\n"
    text_box.insert(END,greet)
    text_box.insert(END,message)
    text_box.insert(END,date.today())
    

text_box =Text(height =3)

btn =Button(text="Begin",command=display,height=1,bg="#05639D",fg="white")

lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

window.mainloop()
    