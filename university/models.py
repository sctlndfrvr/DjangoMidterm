from django.db import models

# Create your models here.
class Professor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    department = models.CharField(max_length=50)

class Course(models.Model):
    title = models.CharField(max_length=150)
    code=models.CharField(max_length=10, unique=True)
    professor = models.ForeignKey(Professor, on_delete=models.CASCADE)
    credits = models.IntegerField(default = 0)
    semester = models.CharField(max_length=10, choices=[('Spring','Spring'),('Fall','Fall')])

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    enrollment_year = models.IntegerField()
    major = models.CharField(max_length=50)
    photo = models.ImageField(upload_to='student_photos/')

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    grade = models.CharField(max_length=2, null = True, blank = True)

    class Meta:
        unique_together = ('student', 'course')

