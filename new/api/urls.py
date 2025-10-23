from django.urls import path
from . import views
urlpatterns = [
    path('instructors/',views.view_instructor,name='instructors'),
    path('add_inst/',views.add_instructor,name='add_inst'),
    path('update_inst/<int:pk>',views.update_instructoer,name="update_inst"),
    path('delete_inst/<int:pk>',views.delete_instructor,name='delete_inst'),
    path('students/',views.students,name='students'),
    path('add_st/',views.add_student,name='add_st'),
    path('update_st/<int:pk>',views.update_student,name='update/st'),
    path('delete_st/<int:pk>',views.delete_student,name="delete_st"),
    path('courses/',views.courses,name='courses'),
    path('add_co/',views.add_course,name='add_co'),
    path('update_co/<int:pk>',views.update_course,name='update_co'),
    path('delete_co/<int:pk>',views.delete_course,name="delete_co"),
    path('co_in_st/<int:pk>',views.co_in_st,name="co_in_st"),
    path('st_co/<int:pk>',views.studentwithcourses,name="st_co")


]
