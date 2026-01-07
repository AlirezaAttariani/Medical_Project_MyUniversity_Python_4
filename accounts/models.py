from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    ROLE_CHOISES = (
       ('user','User'),
       ('doctor','Doctor'),
      )

    role = models.CharField( max_length = 10 , choices = ROLE_CHOISES )
    phone = models.CharField( max_length = 20 , null = True , blank = True)
    medical_number = models.CharField( max_length = 50 , null = True , blank = True)


class FavoriteDoctor(models.Model):

    user = models.ForeignKey(User ,
                              on_delete = models.CASCADE)
    
    doctor = models.ForeignKey('doctors.Doctor' , 
                               on_delete = models.CASCADE )
