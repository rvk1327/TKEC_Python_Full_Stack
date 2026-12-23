# Tkinter layouts classified into 3 parts
#   1. Pack() : one by one
#   2. Place() : X and Y Coordination
#   3. Grid() : Rows and Columns

# Tkinter with Pack
from tkinter import *;

root = Tk();
root.title("TKinter Pack");
root.geometry("500x500");

lbl = Label(text="TKEC", font=("Matura MT Script Capitals",28));
lbl.pack();

txt = Entry();
txt.pack();

btn = Button(text="Click");
#btn.pack();


root.mainloop();