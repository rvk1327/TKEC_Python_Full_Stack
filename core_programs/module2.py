#import module1 as m;

#print(module1.lst);
#print(m.lst);
#print(m.dt);
#m.display();

#from module1 import display,dt;
from module1 import *;

print(dt);
display();
print(lst);