from django.shortcuts import render, redirect
from django.contrib.auth.models import User, auth
from django.contrib import messages
from django.contrib.auth import login as auth_login
from collegeapp.models import student
from django.contrib.auth.decorators import login_required
# Create your views here.
def aboutus(request):
    return render(request,'aboutus.html')
def addstudent(requset):
    return render(requset,'addstudent.html')
def adminhome(request):
    return render(request,'adminhome.html')
def contact(request):
    return render(request,'contact.html')
def home(request):
    return render(request,'home.html')
def login(request):
    return render(request,'login.html')
def signup(request):
    return render(request,'signup.html')
def userhome(request):
    return render(request,'userhome.html')
def viewstudent(request):
    return render(request,'viewstudent.html')
def viewteacher(request):
    return render(request,'viewteacher.html')
def editstudent(request):
    return render(request,'editstudent.html')


def signup(request):
    if request.method == "POST":
        f_name = request.POST['f_name']
        l_name = request.POST['l_name']
        u_name = request.POST['u_name']
        email = request.POST['email']
        e_pass = request.POST['e_pass']
        c_pass = request.POST['c_pass']
        
        if e_pass == c_pass:
            if User.objects.filter(username=u_name).exists():
                messages.info(request, 'The user already exists')
                return redirect('signup')
            else:
                user = User.objects.create_user(
                    first_name=f_name,
                    last_name=l_name,
                    username=u_name,
                    email=email,
                    password=c_pass
                )
                user.save()
                return redirect('login')
        else:
            messages.info(request, 'Passwords do not match')
            return redirect('signup')
    return render(request, 'signup.html')
    
def diffuser(request):
    if request.method == "POST":
        uname = request.POST['uname']
        pwd = request.POST['pwd']
        user = auth.authenticate(username=uname, password=pwd)

        if user is not None:
            if user.is_staff:
                auth_login(request, user) 
                return redirect('adminhome')
            else:
                auth_login(request, user)
                return redirect('userhome')
        else:
            messages.info(request, 'Invalid credentials')
            return redirect('login')
def add_student(request):
    if request.method=='POST':
        st_name=request.POST['st_name']
        st_add=request.POST['st_add']
        st_pho=request.POST['st_pho']
        st_age=request.POST['st_age']
        st_gal=request.POST['st_gal']
        st_cou=request.POST['st_cou']
        st_photo = request.FILES.get('st_photo')
        st = student(
           st_name=st_name,
           st_add=st_add,
           st_pho=st_pho,
           st_age=st_age,
           st_gal=st_gal,
           st_cou=st_cou,
           st_photo=st_photo 
       )

        st.save()
        return redirect('viewstudent')
@login_required
def dis_student(request):
    st_table = student.objects.all()
    return render(request, 'viewstudent.html', {'result': st_table})
def ed_student(request,id):
    student_id=student.objects.get(id=id)
    return render(request,'editstudent.html',{'id_edit':student_id})
def student_edit(request,id):
    if request.method=='POST':
        student_item=student.objects.get(id=id)
        student_item.st_name=request.POST['st_name']
        student_item.st_add=request.POST['st_add']
        student_item.st_pho=request.POST['st_pho']
        student_item.st_age=request.POST['st_age']
        student_item.st_gal=request.POST['st_gal']
        student_item.st_cou=request.POST['st_cou']
        student_item.st_photo=request.FILES.get('st_photo')    
        student_item.save()
        return redirect('viewstudent')
def student_del(request,id):
    item_student=student.objects.get(id=id)
    item_student.delete()
    return redirect('viewstudent')
@login_required
def dis_teacher(request):
    users = User.objects.all()
    return render(request, 'viewteacher.html', {'users': users})
@login_required
def teacher_del(request, id):
    if request.method == 'POST':
        if request.user.is_staff:  
            user_to_delete = User.objects.get(id=id)
            user_to_delete.delete()
            messages.success(request, 'User deleted successfully')
        else:
            messages.error(request, 'You do not have permission to delete users')
    return redirect('dis_teacher')
def logout(request):
    auth.logout(request)
    return redirect('login')