fobj = open("A:/Classes/KEC/files/sampledata.txt","r");
#content = fobj.read();
content = fobj.read(100);
print(content);
print(fobj.tell()); #cursor position
content = fobj.read(100);
print(content);
fobj.seek(0); #cursor move to first position
content = fobj.read(100);
print(content);
fobj.seek(0);

line1 = fobj.readline();
print(line1);
line2 = fobj.readline();
print(line2);
fobj.close();