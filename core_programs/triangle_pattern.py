#triangle pattern

x = 0;

for r in range(4):
    for c in range(r,4):
        x = x + 1;
        print(x, ' ', end='');
    print();