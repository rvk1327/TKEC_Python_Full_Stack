num = 75894;

largest = 0;

while(num > 0):
    digit = int(num % 10);
    if(largest < digit):
        largest = digit;
    num = int(num / 10);

print(largest);