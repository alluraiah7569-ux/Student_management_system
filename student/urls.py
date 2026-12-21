
# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.dashboard, name='dashboard'),

#     path('students/', views.students, name='students'),

#     path('marks/', views.marks, name='marks'),

#     path('attendance/', views.attendance, name='attendance'),
# ]


from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('students/', views.students, name='students'),
    path('attendance/', views.attendance, name='attendance'),
    path('marks/', views.marks, name='marks'),
]