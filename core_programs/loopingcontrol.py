st = "hello world";

#for st1 in st:
    #if(st1 == 'c'):
     #   break;
    #print(st1);

for x in range(5):
    print(x , end='');

print();

for x in range(20,30):
    print(x , '  ' , end='');

print();

for x in range(20,30,2):
    print(x , end='');

print();
#inner loop

for r in range(10):
    if((r==0) | (r==9)):
        for c in range(10):
            print(" * ", end='');
    else:
        for c in range(10):
            if((c==0) | (c==9)):
                print(" * ", end='');
            else:
                print("   ", end='');
    print();
        

