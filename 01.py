
from tkinter import *

window = Tk()
window.title("Registry form")
window.geometry("300x400")

Label(window,text="Name").place(x=20, y=20)
name=StringVar()
Entry(window,textvariable=name).place(x=80, y=20)

# we need two Radiobuttons for Gender section of our form
Label(window,text="Gender:").place(x=20, y=60)
gender = StringVar()
Radiobutton(
    window,
    text="Male",
    variable=gender,
    value="male"
).place(x=20, y=90)

Radiobutton(
    window,
    text="Female",
    variable=gender,
    value="female"
).place(x=20, y=110)

# building a function to connect to the button
def show():
    print(gender.get())
    print(python.get())
    print(SQL.get())
    print(Data_Analysis.get())

Button(window,width=10, text="Show", command=show).place(x=20, y=150)

# we need to create three Ceckbuttons for skill section of our form
Label(window,text="Skills:").place(x=20, y=180)
python=BooleanVar()
Checkbutton(window,text="Python",variable=python).place(x=20, y=210)

SQL=BooleanVar()
Checkbutton(window,text="SQL",variable=SQL).place(x=20, y=230)

Data_Analysis=BooleanVar()
Checkbutton(window,text="Data Analysis",variable=Data_Analysis).place(x=20, y=250)

Button(
    window,
    text="Show",
    command=show
).place(x=20, y=280)
window.mainloop()
