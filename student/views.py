# from django.shortcuts import render

# # Create your views here.

# from django.shortcuts import render
# from .models import (
#     Student,
#     Marks,
#     Attendance,
#     FeePayment
# )
from django.shortcuts import render
from .models import Student, Attendance, Marks, FeePayment

def dashboard(request):
    context = {
        'total_students': Student.objects.count(),
        'total_attendance': Attendance.objects.count(),
        'total_marks': Marks.objects.count(),
        'active_students': Student.objects.count(),
        'recent_attendance': Attendance.objects.order_by('-date')[:5],
    }
    return render(request, 'dashboard.html', context)


def students(request):
    data = Student.objects.all()
    return render(request, 'student.html', {'students': data})


def attendance(request):
    data = Attendance.objects.all()
    return render(request, 'attendance.html', {'attendance': data})


def marks(request):
    data = Marks.objects.all()
    return render(request, 'marks.html', {'marks': data})

# 1. Dashboard Page
def dashboard(request):
    context = {
        'total_students': Student.objects.count(),
        'total_marks': Marks.objects.count(),
        'total_attendance': Attendance.objects.count(),
        'total_fees': FeePayment.objects.count(),
    }

    return render(request, 'dashboard.html', context)


# 2. Students Page
# def students(request):
#     student_data = Student.objects.all()

#     return render(
#         request,
#         'students.html',
#         {'students': student_data}
#     )
def students(request):
    students = Student.objects.all()
    return render(request, 'student.html', {'students': students})




# 3. Marks Page
def marks(request):
    marks_data = Marks.objects.select_related('student').all()

    return render(
        request,
        'marks.html',
        {'marks': marks_data}
    )


# 4. Attendance Page
# def attendance(request):
#     attendance_data = Attendance.objects.select_related('student').all()

#     return render(
#         request,
#         'attendance.html',
#         {'attendance': attendance_data}
#     )
def attendance(request):
    attendance = Attendance.objects.all()
    return render(request, 'attendence.html', {'attendance': attendance})