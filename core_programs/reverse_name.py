lst = ["python","java","html","css","reactjs"];
print(lst);

#two pointer approach

x = 0;
y = len(lst)-1;

while(x<y):
    temp = lst[x];
    lst[x] = lst[y];
    lst[y] = temp;

    x = x + 1;
    y = y - 1;

print(lst);


lst = [10,20,30,40];
lst1 = lst[::-1];
lst = lst1;
lst1.append(100);
print(lst1);
print(lst);