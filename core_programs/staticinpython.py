#Static

class Product:

    #static method
    @staticmethod
    def productInfo():
        print("Product ID : P-1");
        print("Product Name: Laptop");
        print("Price : 75000.00");

    @staticmethod
    def salesInfo():
        print("Total Amount : 80000.00");

#p = Product();
#p.productInfo();
Product.productInfo();
Product.salesInfo();