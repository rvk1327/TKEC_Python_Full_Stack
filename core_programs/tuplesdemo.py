tu = (10,20,"welcome",True,12.34);
print(tu);

for x in tu:
    print(x);

for x in range(len(tu)):
    print(tu[x]);

print(tu[1:3]);
print(tu[1:]);

tu = (10,20,30,40,50,10);
print(max(tu));
print(min(tu));
#tu.clear();
print(tu);
#tu.append(70);

tu = ("emp-1","abc",35000.00);
lst = list(tu); #convert tuples to list
lst[2] = 55000.00;
tu = tuple(lst); # convert list to tuples
print(tu);