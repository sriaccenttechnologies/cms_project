from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

#-------------------------------------------
class  custom_user(AbstractUser):
    ROLE_CHOICE=(('admin','admin'),('staff','staff'),('accountant','accountant'),('student','student'))
    role=models.CharField(max_length=20,choices=ROLE_CHOICE)

    def __str__(self):
        return self.username
#---------------------------------------------------
class student_model(models.Model):
    id=models.AutoField(primary_key=True)
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,
                              related_name="student_model" ,null=True,blank=True)
    regno=models.PositiveIntegerField(unique=True,editable=False,null=True,blank=True)
    name = models.CharField( max_length=50,null=True,blank=True)
    dob=models.DateField()
    #GENDER_CHOICE=(('male','male'),('female','female'),('others','others'))
    gender=models.CharField(max_length=10,null=True,blank=True)
    #DEPARTMENT_CHOICE=(('CSE','CSE'),('ECE','ECE'),('EEE','EEE'))
    department=models.CharField(max_length=10,null=True,blank=True)
    language_known=models.JSONField(default=list,null=True,blank=True)
    mobileno=models.CharField(max_length=10,null=True,blank=True)
    email=models.EmailField(max_length=50,null=True,blank=True)
    address=models.TextField(null=True,blank=True)
    photo=models.ImageField(upload_to='student_image/',null=True,blank=True)

    def __str__(self):
        return self.name
#---------------------------------------------------





