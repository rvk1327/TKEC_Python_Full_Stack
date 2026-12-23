class Student:   

    #function definitions
    def studentData(self,rno,stname,emailid): #kec is a class variable accessor
        print("Roll No: ",rno);
        print("Name : ",stname);
        print("Email ID : ", emailid);
        print("College Name : " , self.college_name);
        self.college_name = "The Kaveri Arts and Science College";
        self.dept = "CSE,AIDS,IT"; # class variable
        #endangered

    def studentMark(self):
        print("College Name : " , self.college_name);
        print("Department : ", self.dept);

    #class variables
    college_name = "TKEC";

st = Student(); #constructor
st.studentData(rno="st-2",stname="def",emailid="def@gmail.com");
st.studentMark();


st1 = Student();
st1.studentData('st-3','ghi','ghi@gmail.com');