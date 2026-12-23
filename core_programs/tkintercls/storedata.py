import mysql.connector

rno = input("Enter Roll No : ");
stname = input("Enter Name : ");
emailid = input("Enter Email ID : ");

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    db="tkec",
    port=3306    
)

query = """
    insert into student values(%s,%s,%s)
""";

values = (rno,stname,emailid);

c = con.cursor();
c.execute(query,values);
con.commit();

print("Data Stored Successfully...");