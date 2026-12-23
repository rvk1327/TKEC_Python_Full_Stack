from tkinter import *;
root = Tk();
root.title("Grid Layout");
root.geometry("500x500");

lbl_user = Label(text = "Enter User Name : " , font=("Arial",16));
lbl_user.grid(row="0", column="0");

txt_user = Entry(font=("Arial",16));
txt_user.grid(row="0", column="1");

lbl_pass = Label(text="Enter Password" , font=("Arial",16));
lbl_pass.grid(row="1", column=0);

txt_pass = Entry(font=("Arial",16));
txt_pass.grid(row="1",column=1);

btn_login = Button(text="Login", font=("Arial",16));
btn_login.grid(row="2", column="0");


root.mainloop();