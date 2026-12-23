#Encapsulation
#   Wrapping of properties and values can be grouped into single unit
#   That is class or an object

class Cls1:

    college_name = "TKEC";

    def display1(self):
        print("Welcome " , self.college_name);

    def display2(self):
        print("Hello  " ,self.college_name);

class Cls2: # Data Binding

    lib_name="";

    def func1(self):
        self.lib_name = "ABC Library";

    def func2(self):
        print("Library Name " , self.lib_name);


c1 = Cls1();
c1.display1(); 
c1.display2();

c2 = Cls2();
c2.func1();
c2.func2();