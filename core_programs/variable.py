a = 100;
print(type(a));
a = "welcome";
print(type(a));

a,b,c = 100,"welcome",True;
print(a);
print(b);
print(c);

x = 10; y = 20;
#x,y = y,x;
#print(y);

z = x; # z (10)
x = y; # x (20)
y = z; # y (10);
print(x,y); 

a = b = c = 100;
print(a);
print(b);
print(c);