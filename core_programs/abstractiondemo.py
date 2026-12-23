#Abstraction
#   Function declaration from super class
#   Function definition to sub class

from abc import ABC, abstractmethod;

class Abs1 (ABC):

    def display1(self):
        print("Welcome to Abstraction");

    @abstractmethod
    def display2(self):
        pass;

class Abs2 (Abs1):

    def display2(self):
        print("This is an abstract method");

ab = Abs2();
ab.display1(); # class method
ab.display2(); # abstract method