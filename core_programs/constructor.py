#Phase-1
#   To make or build an object
#   It's a function

#Phase-2
#   Function name should "__init__()"
#   Constructor returns an object of that class
#   When an object create constructor will be called automatically

#Phase-3
#   Constructor has 2 types
#       Parameterized constructor : with arguments
#       Default Constructor : without arguments

class Employee:

    #constructor
    def __init__(self, emp_category):
        print("Company Name: XYZ Pvt Ltd");
        print("Employee Category : ", emp_category);

    #Normal function
    def employeeData(self):
        print("Employee ID : emp-1");
        print("Employee Name : abc");
        print("Salary : 40000.00");

emp = Employee("B");
#emp.__init__("C");
emp.employeeData();

#Return: Right side value move to left side memory