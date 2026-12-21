# from django.contrib import admin
# from.models import student,Marks



# # Register your models here.


# admin.site.register(student)
# admin.site.register(Marks)



# from django.contrib import admin
# from .models import Student, Marks

# admin.site.register(Student)
# admin.site.register(Marks)



from django.contrib import admin
from .models import (
    Student,
    Marks,
    Course,
    Teacher,
    Attendance,
    FeePayment
)

admin.site.register(Student)
admin.site.register(Marks)
admin.site.register(Course)
admin.site.register(Teacher)
admin.site.register(Attendance)
admin.site.register(FeePayment)
