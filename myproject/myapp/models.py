from django.db import models


# Create your models here.
# models.py

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()

    def __str__(self):
        return self.name

    


    
# 1. *Student Registration Form*

#    * Fields: name, email, age, course
#    * Save data and show success message.


class StudentRegistration(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    age=models.IntegerField()
    course=models.CharField(max_length=100)

    def __str__(self):
        return self.name



# 4. *Job Application Form*

#    * Fields: full_name, email, position (choice: Developer, Tester, Designer), resume (FileField).
#    * Validate that email is unique.


class JobApplication(models.Model):
    POSITION_CHOICES = [
        ("DEV", "Developer"),
        ("TST", "Tester"),
        ("DSN", "Designer"),
    ]
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)   # 🟢 unique=True → DB la duplicate email ku place kedayaadhu
    position = models.CharField(max_length=3, choices=POSITION_CHOICES)
    resume = models.FileField(upload_to="resumes/")





from django.db import models
from django import forms

# ---------- Model ----------
class Appointment(models.Model):
    patient_name = models.CharField(max_length=100)
    doctor_name = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()

    class Meta:
        unique_together = ("doctor_name", "date", "time")  # DB-level

    def __str__(self):
        return f"{self.patient_name} with Dr. {self.doctor_name} on {self.date} at {self.time}"




# 🔹 1. OneToOne (1:1)

# 👉 Example: **User ↔ Profile**
# ------------------------------------------------- |
# | **OneToOne**   | User ↔ Profile    | Profile admin shows `user` field   | `user.profile` , `profile.

from django.contrib.auth.models import User

class Register(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE) 
    bio = models.TextField(max_length=500, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True)

    def __str__(self):
        return f"{self.user.username}'s profile"
    


# **************************************************************
# 🔹 2. OneToMany (1\:M)

# 👉 Example: **Author ↔ Books**


#j.k ram==>book1,book2,book3

#book1==>j.k ram



class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=200,unique=True)
    publication_date = models.DateField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE)  # Foreign Key to Author

    def __str__(self):
        return self.title




# **************************************************************

# 3. ManyToMany (M\:M)

# 👉 Example: **Student ↔ Courses**




class Course(models.Model):
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.title

class Student(models.Model):
    name = models.CharField(max_length=100)
    courses = models.ManyToManyField(Course)

    def __str__(self):
        return self.name
    


# **************************************************************
