from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate,login,logout,get_user_model
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.contrib import messages
from.models import *

User=get_user_model() #'custom_user'

def index(reuqest):
     return render(reuqest,'index.html')

def user_register(request):
    if request.method=="POST":
        username=request.POST.get("username")
        email=request.POST.get("email")
        role=request.POST.get("role")
        password=request.POST.get("password")
        cpassword=request.POST.get("cpassword")

        if(password!=cpassword):
            messages.error(request,'password and cpassword do not match')
            return render(request,'custom_user/user_register.html')

        if User.objects.filter(username=username).exists():
            
            messages.error(request,'User Name Already Exists')
            return render(request,'custom_user/user_register.html')

        User.objects.create_user(username=username,password=password,email=email,role=role)

        return redirect('user_login')

    return render(request,'custom_user/user_register.html')
#-------------------------------------------
def user_login(request):
    if request.method=="POST":
        username=request.POST.get("username")        
        password=request.POST.get("password")
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            if user.role=='admin':
                return redirect('admin_dashboard')

            if user.role=='student':
                            return redirect('student_dashboard')
            
    return render(request,'custom_user/user_login.html')
#----------------------------------
def user_logout(request):
    logout(request)
    return redirect('user_login')

def admin_dashboard(request):
    return render(request,'admin/admin_dashboard.html')

def student_dashboard(request):
    return render(request,'student/student_dashboard.html')
#---------------------------student_module(start)-------------------------------
#----------------------------------------------
def save_student_model(request):
     if request.method=="POST":
        try:
            with transaction.atomic():
                last_student=student_model.objects.order_by('-regno').first()
                if last_student:
                    regno=last_student.regno+1
                else:
                    regno=1001

                academic_year=request.POST.get('academic_year')
                name=request.POST.get('name')
                dob=request.POST.get('dob')
                gender=request.POST.get('gender')
                department=request.POST.get('department')
                year=request.POST.get('year')
                language_known=request.POST.getlist('language_known')
                mobileno=request.POST.get('mobileno')
                email=request.POST.get('email')
                address=request.POST.get('address')
                photo=request.FILES.get('photo')

                user=User.objects.create_user(username=str(regno),password=name,role='student')
                print(user.id)

                student=student_model(
                    user=user,
                    academic_year=academic_year,
                    regno=regno,
                    name=name,
                    dob=dob,
                    gender=gender,
                    department=department,
                    year=year,
                    language_known=language_known,
                    mobileno=mobileno,
                    email=email,
                    address=address,
                    photo=photo
                )
                student.save()
                
                messages.success(request,'Student Details saved Successfully')
                return redirect('admin_dashboard')
        except Exception as e:
             messages.error(request,str(e))
             
     return render(request,'student/save_student_model.html')

#-------------------------------------------------------------------
def update_student_model(request,id):
     data=student_model.objects.get(id=id)
     if request.method=="POST":
        data.academic_year=request.POST.get('academic_year')
        data.name=request.POST.get('name')
        data.dob=request.POST.get('dob')
        data.gender=request.POST.get('gender')
        data.department=request.POST.get('department')
        data.year=request.POST.get('year')
        data.language_known=request.POST.getlist('language_known')
        data.mobileno=request.POST.get('mobileno')
        data.email=request.POST.get('email')
        data.address=request.POST.get('address')
        data.photo=request.FILES.get('photo')
        data.save()
        messages.success(request,'Student Details are Updated Successfully')
        return redirect('list_all_student_model')
     return render(request,'student/update_student_model.html',{'data':data})
#-------------------------------------------------------------------
def delete_student_model(request, id):
    with transaction.atomic():
        data =student_model.objects.get(id=id)
        photo = data.photo
        user = data.user
        if user:
            user.delete()
        data.delete()

        if photo:
            photo.delete(save=False)
    
    messages.success(request,'Student Details are Deleted Successfully')
    return redirect('list_all_student_model')
#--------------------------------------------------------------------
def  list_all_student_model(request):
     data=student_model.objects.all()
     return render(request,'student/list_all_student_model.html',{'data':data})
#--------------------------------------------------------------------
def list_single_student_model(request,id):
     data=student_model.objects.get(id=id)
     return render(request,'student/list_single_student_model.html',{'data':data})
#---------------------------student_module(end)-------------------------------


#---------------------------exam_module(start)-------------------------------
def  save_exam_mark(request):
     return render(request,'exam/save_exam_mark.html')

#---------------------------exam_module(end)-------------------------------













