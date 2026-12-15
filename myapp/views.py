from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate,login,logout,get_user_model
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.contrib import messages
from.models import *

User=get_user_model()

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
            print('hai error')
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

#----------------------------------------------
def save_student_model(request):
     if request.method=="POST":
        try:
            with transaction.atomic():
                last_student=student_model.objects.select_for_update().order_by('-regno').first()
                last_student=last_student
                if last_student:
                    regno=last_student.regno+1
                else:
                    regno=1001

                print(regno)

                name=request.POST.get('name')
                dob=request.POST.get('dob')
                gender=request.POST.get('gender')
                department=request.POST.get('department')
                language_known=request.POST.getlist('language_known')
                mobileno=request.POST.get('mobileno')
                email=request.POST.get('email')
                address=request.POST.get('address')
                photo=request.FILES.get('photo')

                student=student_model(
                    regno=regno,
                    name=name,
                    dob=dob,
                    gender=gender,
                    department=department,
                    language_known=language_known,
                    mobileno=mobileno,
                    email=email,
                    address=address,
                    photo=photo
                )
                
                username=str(student.regno)
                password=str(student.name)
                
                user=User.objects.create_user(username=username,password=password,role='student')
                print('saved')
                student.user=user
                student.save()
                
                messages.success(request,'Student Details saved Successfully')
        except Exception as e:
             messages.success(request,str(e))
             

             
     return render(request,'student/save_student_model.html')









