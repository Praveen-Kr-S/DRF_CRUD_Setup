
from django.urls import path
from .views import *

urlpatterns = [
    path('',AllStudents.as_view()),
    path('add/',AddStudent.as_view()),
    path('edit/<int:id>/',EditStudent.as_view()),
    path('delete/<int:id>/',DeleteStudent.as_view())

]
