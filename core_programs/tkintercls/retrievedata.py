import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    db="tkec"
)

c = con.cursor();
query = "select * from student";
c.execute(query);
data = c.fetchall();

#print(data);

for x in data:
    for y in x:
        print(y, '\t',end='');
    print();


con.commit();