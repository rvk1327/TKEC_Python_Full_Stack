#function definition
def display():
    print('welcome to function');
    #dsgfhsdjgfhdshgsu

display(); # function call

#Function with return type with arguments
def calc(a,b):
    c = a+b;
    return c;

res1 = calc(10,20); #30
print(res1);

#Function with return type without arguments
def calc2():
    return 30+40;

res2 = calc2(); # 70
print(res2);

#Function without return with arguments
def studentData(rno,stname,emailid):
    print(rno);
    print(stname);
    print(emailid);

studentData('st-1','abc','abc@gmail.com');

#Function without return type without arguments
def employeeData():
    print("EMP-1");
    print(55000.00);
    print(1000.00);


employeeData();

# Features of function

#Default argument
def product(price, product_name="Laptop"):
    print(product_name);
    print(price);

product(55000.00,"Projector");

#Order of arguments
def sales(billno,pname,amt):
    print("Bill No : " , billno);
    print("Product Name : ", pname);
    print("Amount : " , amt);

sales(amt = 55000.00,billno = "B-1",pname="Laptop");

#multiple return values
def LogicalRegression():
    return 1,2,3,4,5;
a,b,c,d,e = LogicalRegression(); # 1,2,3,4,5

print(d);

#variable arguments
def display1(*x):
    print(x);
    

display1("abc","st-1",98.12);
display1('abc','st-1',98.12,97.56,99.13);

#keyword arguments
def display2(**x):
    print(x);

display2(name="abc",rank=1,mark1=98.12,mark2=97.45);





