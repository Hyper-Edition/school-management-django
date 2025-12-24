from django.urls import path
from collegeapp import views

urlpatterns = [
    path('aboutus', views.aboutus, name='aboutus'),
    path('addstudent', views.addstudent, name='addstudent'),
    path('adminhome', views.adminhome, name='adminhome'),
    path('contact', views.contact, name='contact'),
    path('', views.home, name='home'),
    path('login', views.login, name='login'),
    path('signup', views.signup, name='signup'), 
    path('userhome', views.userhome, name='userhome'),
    path('viewstudent', views.dis_student, name='viewstudent'),
    path('viewteacher', views.dis_teacher, name='viewteacher'),
    path('editstudent', views.editstudent, name='editstudent'),
    path('diffuser', views.diffuser, name='diffuser'),
    path('add_student', views.add_student, name='add_student'),
    path('dis_student', views.dis_student, name='dis_student'), 
    path('ed_student/<int:id>', views.ed_student, name='ed_student'),
    path('student_edit/<int:id>', views.student_edit, name='student_edit'),
    path('student_del/<int:id>', views.student_del, name='student_del'),
    path('dis_teacher', views.dis_teacher, name='dis_teacher'),
    path('teacher_del/<int:id>', views.teacher_del, name='teacher_del'),
    path('logout', views.logout, name='logout'),
]