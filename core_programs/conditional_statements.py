x = 300;
y = 300;

if(x > 50):
    print("X is greater than 50");

if(x > y): # 300 > 300
    print("X is greater than Y");
else:
    print("Y is greater than X");

#elif ladder
if(x > y): # 300 > 300
    print("X is greater than Y");
elif(y > x): # 300 > 300
    print("Y is greater than X");
else:
    print("Both values are equal");

a = 95; b = 75; c = 90;

if(a > b):
    if(a > c):
        print("A is greater");
    else:
        print("C is greater");
else:
    if(b > c):
        print("B is greater");
    else:
        print("C is greater");