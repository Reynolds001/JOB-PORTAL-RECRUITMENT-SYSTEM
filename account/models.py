from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):

 ROLE_CHOICES= (
   ('admin','Admin'),
   ('editor','Editor'),
   ('viewer', 'Viewer'),



 )

 role=models.CharField(max_length=10, choices=ROLE_CHOICES, default='viewer') # Default role is 'viewer'

 