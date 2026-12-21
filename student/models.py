# from django.db import models

# # Create your models here.


# class student(models.Model):
#     roll = models.CharField(max_length=10,unique=True)
#     name = models.CharField(max_length=100)
#     age = models.CharField()
#     course = models.CharField(max_length=20)
#     def __str__(self):
#         return f"{self.roll} - {self.name}"


# class Marks(models.Model):
#     student = models.ForeignKey(student,on_delete=models.CASCADE)
#     telugu = models.IntegerField()
#     english = models.IntegerField()
#     maths = models.IntegerField()
#     science = models.IntegerField()
#     def __str__(self):
#         return self.student.name


from django.db import models

class Student(models.Model):
    roll = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=20)
    course_details = models.ForeignKey(
    "Course",
    on_delete=models.SET_NULL,
    null=True,
    blank=True
)

    def __str__(self):
        return f"{self.roll} - {self.name}"


class Marks(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    telugu = models.IntegerField()
    english = models.IntegerField()
    maths = models.IntegerField()
    science = models.IntegerField()

    def __str__(self):
        return self.student.name



from django.db import models


# 1. Course Table
class Course(models.Model):
    course_name = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)
    department = models.CharField(max_length=100)

    def __str__(self):
        return self.course_name


# 2. Teacher Table
class Teacher(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    course = models.ForeignKey(
        Course,
        on_delete=models.SET_NULL,
        null=True
    )

    def __str__(self):
        return self.name


# 3. Attendance Table
class Attendance(models.Model):
    student = models.ForeignKey(
        "Student",
        on_delete=models.CASCADE,
        related_name="attendance_records"
    )
    date = models.DateField()
    status = models.CharField(
        max_length=10,
        choices=[
            ("Present", "Present"),
            ("Absent", "Absent"),
            ("Leave", "Leave")
        ]
    )

    def __str__(self):
        return f"{self.student.name} - {self.date}"


# 4. Fee Payment Table
class FeePayment(models.Model):
    student = models.ForeignKey(
        "Student",
        on_delete=models.CASCADE,
        related_name="fee_payments"
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=[
            ("Paid", "Paid"),
            ("Pending", "Pending")
        ]
    )

    def __str__(self):
        return f"{self.student.name} - {self.amount}"
