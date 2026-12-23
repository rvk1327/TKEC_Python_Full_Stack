class ClassA:
    def display1(self):
        print("Display-1");

class ClassB (ClassA):
    def display2(self):
        print("Display-2");

class ClassC (ClassB):
    def display3(self):
        print("Display-3");

clsC = ClassC();
clsC.display1(); # class A
clsC.display2(); # class B
clsC.display3(); # class C