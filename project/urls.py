"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include

from django .conf import settings 
from django.conf.urls.static import static
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("__reload__/", include("django_browser_reload.urls")),
    path('',views.index,name='index'),
#----------------------------------------------------------------
    path('user_register/',views.user_register,name='user_register'),
    path('user_login/',views.user_login,name='user_login'),
    path('user_logout/',views.user_logout,name='user_logout'),
    path('admin_dashboard/',views.admin_dashboard,name='admin_dashboard'),
    path('student_dashboard/',views.student_dashboard,name='student_dashboard'),
    #---------------------------student_module(start)-------------------------------
    path('save_student_model/',views.save_student_model,name='save_student_model'),
    path('update_student_model/<int:id>',views.update_student_model,name='update_student_model'),
    path('delete_student_model/<int:id>',views.delete_student_model,name='delete_student_model'),
    path('list_all_student_model/',views.list_all_student_model,name='list_all_student_model'),
    path('list_single_student_model/<int:id>',views.list_single_student_model,name='list_single_student_model'),
#---------------------------student_module(end)-------------------------------

#---------------------------exam_module(start)-------------------------------
path('save_exam_mark/',views.save_exam_mark,name='save_exam_mark'),
#---------------------------exam_module(end)-------------------------------

     
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
