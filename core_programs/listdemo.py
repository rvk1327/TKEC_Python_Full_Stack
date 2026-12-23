lst = ["emp-1","abc",30000.00,3,10.00];
print(type(lst));

# emp-1 abc 30000.00    3   10.00
#   0   1   2           3   4
print(lst);
print(lst[2]);

#method #1
for x in lst:
    print(x);

for i in range(len(lst)):
    print(lst[i]);

j = 0;
while(j < len(lst)):
    print(lst[j]);
    j = j + 1;

print( "abc" in lst);
print( "abc" not in lst);

lst = [10,20,30,40,50];
#slicing

print(lst[0:2]);
print(lst[2:]);
print(lst[0::2]);
print(lst[-4:-1]);

#list functions
lst.append(60);
print(lst);
lst.insert(3,70);
print(lst);
lst.pop();
print(lst);
lst.remove(70);
print(lst);
del lst[2];
print(lst);

lst = [10,20,20,30,40,50,40];
print(lst.count(50));

lst1 = [60,70,80];
#lst.append(lst1);
lst.extend(lst1);
print(lst);

lst2 = [55,27,32,10,51];
lst2.sort();
print(lst2);






