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
    academic_year=models.CharField(max_length=10,null=True,blank=True)
    regno=models.PositiveIntegerField(unique=True,editable=False,null=True,blank=True)
    name = models.CharField( max_length=50,null=True,blank=True)
    dob=models.DateField()
    #GENDER_CHOICE=(('male','male'),('female','female'),('others','others'))
    gender=models.CharField(max_length=10,null=True,blank=True)
    #DEPARTMENT_CHOICE=(('CSE','CSE'),('ECE','ECE'),('EEE','EEE'))
    department=models.CharField(max_length=10,null=True,blank=True)
    year=models.PositiveSmallIntegerField(null=True,blank=True)
    language_known=models.JSONField(default=list,null=True,blank=True)
    mobileno=models.CharField(max_length=10,null=True,blank=True)
    email=models.EmailField(max_length=50,null=True,blank=True)
    address=models.TextField(null=True,blank=True)
    photo=models.ImageField(upload_to='student_image/',null=True,blank=True)

    def __str__(self):
        return self.name
#---------------------------------------------------
class exam_mark(models.Model):
    academic_year=models.CharField(max_length=10)
    student_id=models.ForeignKey(student_model,on_delete=models.PROTECT,related_name='exam_mark')
    exam=models.CharField(max_length=20)
    paper1=models.CharField(max_length=10)
    paper2=models.CharField(max_length=10)
    paper3=models.CharField(max_length=10)
    paper4=models.CharField(max_length=10)
    paper5=models.CharField(max_length=10)
    paper6=models.CharField(max_length=10)
    total_mark=models.PositiveSmallIntegerField()
    total_mark=models.PositiveSmallIntegerField()
    result=models.CharField(max_length=20)
    create_at=models.DateField(auto_now_add=True)
    updated_at=models.DateField(auto_now=True)
    remarks=models.CharField(max_length=100)

    class Meta:
        unique_together=('academic_year','student_id','exam')

    def __str__(self):
        return self.exam
#---------------------------------------------------







