from django.db import models
class Instructor(models.Model):
    name = models.CharField(max_length=20)
    speciality = models.CharField(max_length=40)
    def __str__(self):
        return self.name
class Student(models.Model):
    name = models.CharField(max_length=30)
    email = models.TextField()
    age = models.IntegerField()
    def __str__(self):
        return self.name
class Course(models.Model):
    title = models.CharField(max_length=30)
    description = models.TextField()
    instructor = models.ForeignKey(Instructor,on_delete=models.PROTECT,related_name="courses")
    student = models.ManyToManyField(Student,related_name="student_course")
    def __str__(self):
        return self.title