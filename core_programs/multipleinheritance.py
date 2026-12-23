class MultipleA:
    def display1(self):
        print("Multiple-A");

    def calc(self):
        print(100+200);

class MultipleB:
    def display2(self):
        print("Multiple-B");

    def calc(self):
        print(300+400);

class MultipleC (MultipleA, MultipleB):
    def display3(self):
        print("Multiple-C");

mc = MultipleC();
mc.display1();
mc.display2();
mc.display3();
mc.calc();
mc.calc();

# 3.33: Rust