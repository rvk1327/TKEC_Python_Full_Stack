#Dictionaries
# Unordered, Unindexed, {"key":"value"}, Mutable, does not allow duplicate keys
# Mongo DB / JSON (Java Script Object Notation)

dt = {
    "Name":"ABC",
    "Salary":55000.00,
    "Category":"C",
    "Availability": "True",
    "Leaves":[1,0,1,0,0,1,1,1],
    "Details": {
        "Incentive":1000.00,
        "Location":"Mettur"
    }
}

print(dt);
print(dt['Salary']);
dt['Salary'] = 40000.00;
print(dt['Salary']);
dt['emailid'] = "abc@gmail.com";
print(dt);
del dt['Salary'];
print(dt);
keys = dt.keys();
print(keys);
values = dt.values();
print(values);
keys_values = dt.items();
print(keys_values);

dt = {
    "Name":"ABC",
    "Email ID":"abc@gmail.com",
    "Name1":"ABC"
}

print(dt);


lst = [1,2,3,4,5,6]
k = 2;
#output = [4,5,6,1,2,3]










