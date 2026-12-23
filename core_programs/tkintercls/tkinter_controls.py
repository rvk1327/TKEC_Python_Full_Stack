from tkinter import *;

root = Tk();
root.geometry("1000x1000");
root.title("Tkinter Controls");



#label
lbl = Label(
            text= "TKEC",
            width="100",
            height="2",
            fg="white",
            bg="blue",
            font= ("Century", 16,"bold"),            
        );

#lbl.grid(row=0,column=0);

#Text Box: Entry
txt_name = Entry(
    font=("Century",16,"bold"),
    fg="red",
    borderwidth=5
);
txt_name.grid(row=1,column=0);


stname = StringVar();
def display():
    res = txt_name.get();
    stname.set(res);


btn = Button(text="Click",command=display)
btn.grid(row=1, column=1);




lbl1 = Label(textvariable=stname, font=('Century',16,"bold"), fg="red");
lbl1.grid(row=2,column=0);


#button

def show():
    print("you clicked button");

btn1 = Button(text="Click", 
              command=show,
              bg="green",
              fg='white',
              height="3",
              width="20",
              font=("Arial",14,"bold"));
btn1.grid(row=3, column=0);


user_value = StringVar();
user_pass = StringVar();

txt_user_value = StringVar();
txt_user_pass = StringVar();


lbl_user = Label(text="Enter User Name", 
                 font=("Century",14,"bold"));
lbl_user.grid(row=4, column=0);

txt_user = Entry(font=("Century",14,"bold"), textvariable=txt_user_value);
txt_user.grid(row=4, column=1);


lbl_pass = Label(text="Enter Password", 
                 font=("Century",14,"bold"));
lbl_pass.grid(row=5, column=0);

txt_pass = Entry(font=("Century",14,"bold"), show="*",textvariable=txt_user_pass);
txt_pass.grid(row=5, column=1);

def showData():
    user_data = txt_user.get();
    pass_data = txt_pass.get();
    user_value.set(user_data);
    user_pass.set(pass_data);

def resetData():
    txt_user_value.set("");
    txt_user_pass.set("");





btn_login = Button(text="Login", font=("Century",14,"bold"),fg="white",bg="green", command=showData);
btn_login.grid(row=6, column=0);

btn_cancel = Button(text="Cancel", font=("Century",14,"bold"),fg="white",bg="red", command=resetData);
btn_cancel.grid(row=6, column=1);


lbl_user = Label(fg='green', font=('Century',14,"bold"), textvariable=user_value);
lbl_user.grid(row=8,column=0);

lbl_pass = Label(fg='green', font=('Century',14,"bold"), textvariable=user_pass);
lbl_pass.grid(row=8,column=1);

root.mainloop();