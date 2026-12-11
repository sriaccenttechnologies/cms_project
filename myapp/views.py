from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate,login,logout,get_user_model
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from.models import *

user=get_user_model()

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

        if user.objects.filter(username=username).exists():
            print('hai error')
            messages.error(request,'User Name Already Exists')
            return render(request,'custom_user/user_register.html')

        user.objects.create_user(username=username,password=password,email=email,role=role)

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









