lst = [52,75,12,90,14,85];

fl = float('-inf');
sl = float('-inf');

for x in lst:

    if(x > fl):
        sl = fl;
        fl = x;
    elif((x > sl) and (x != fl)):
        sl = x;

print("Second Largest : " , sl);
print("First Largest : " , fl);

# lst = [10,20,30];
# print(lst[0]);

lst = [10,20,30,10];
print(lst);