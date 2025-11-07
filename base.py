import tkinter as tk
from tkinter import *
from PIL import ImageTk, Image

root = tk.Tk()
root.title('My First Window')


def open():
    global my_img
    top = Toplevel()
    top.title('My Second Window')
    lbl = Label(top, text="Hello World!").pack()
    my_img = ImageTk.PhotoImage(Image.open(
        "C:/Users/jonat/Documents/Coding Practice/new_window/Zoro.png"))
    my_label = Label(top, image=my_img).pack()
    btn2 = Button(top, text="Close Window", command=top.destroy).pack()


btn = Button(root, text='Open Second Window!', command=open).pack()


root.mainloop()
