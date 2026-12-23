from tkinter import *;

root = Tk();
root.title("Tkinter Place");
root.geometry("1000x500");

lbl = Label(text="Enter Name : ", font=("Arial",20));
lbl.place(x = 100, y = 75);

txt = Entry(font=("Arial",20));
txt.place(x = 300, y = 75);

btn = Button(text="Click", font=("Arial",20));
btn.place(x = 300, y = 150);


root.mainloop();