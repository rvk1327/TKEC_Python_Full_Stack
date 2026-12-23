class Customer: #A

    customer_id = "C-1";

    def customerInfo(self):
        print("Customer Name : ABC");
        print("Location: Mettur");

    @staticmethod
    def additionalInfo():
        print("Product Name: HP Pendrive");
        print("Qty : 1");


class Bill (Customer): #B

    def billInfo(self):        
        print("Bill No : B-1");
        print("Total Amount : 10000.00");

    

b = Bill();
b.billInfo(); # class Bill
b.customerInfo(); # class Customer
print(b.customer_id);
Bill.additionalInfo();