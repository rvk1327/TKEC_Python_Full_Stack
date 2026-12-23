class Library:

    def __init__(self):
        print("class Library");

    def info(self):
        print("Library Name: TKEC Library");

    def show(self, libid, libname):
        print(libid);
        print(libname);    

class Book (Library):

    def __init__(self):
        print("Class Book");

    def info(self):        
        print("Book Name: The complete reference of python");

    def info1(self):
        super.info();

    def show(self, book_price):
        print(book_price);

b = Book(); 
b.info();
#b.info1();
b.show("L-1","ABC");