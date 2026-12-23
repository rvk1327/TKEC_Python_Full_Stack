from django.db import models

class Student(models.Model):

    rno=models.CharField(max_length=30,primary_key=True);
    stname=models.CharField(max_length=80);
    emailid=models.CharField(max_length=150);
    rank=models.IntegerField();
