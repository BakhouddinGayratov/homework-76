from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.



class CustomUser(AbstractUser):

    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('teacher', 'Teacher'),
        ('student', 'Student'),
    ]


    phone_number = models.CharField(
        max_length = 20,
        blank = True,
        null = True
    )

    birth_date = models.DateField(
        blank = True,
        null = True
    )

    role = models.CharField(
        max_length = 20,
        choices = ROLE_CHOICES,
        default = 'student'
    )

    def __str__(self):
        return self.username