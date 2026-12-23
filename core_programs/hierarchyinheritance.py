class HierarchyA:
    def calc1(self):
        print(10+20);

class HierarchyB (HierarchyA):
    def calc2(self):
        print(30+40);

class HierarchyC (HierarchyA):
    def calc3(self):
        print(50+60);

hb = HierarchyB();
hb.calc1();
hb.calc2();

hc = HierarchyC();
hc.calc1();
hc.calc3();