from django.db import models
from django.contrib.auth.models import AbstractUser

class  custom_user(AbstractUser):
    ROLE_CHOICE=(('admin','admin'),('staff','staff'),('accountant','accountant'),('student','student'))
    role=models.CharField(max_length=20,choices=ROLE_CHOICE)

    def __str__(self):
        return self.username





