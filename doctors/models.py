from django.db import models
from accounts.models import User

class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete = models.CASCADE)
    city = models.CharField(max_length = 100)
    clinic_address = models.TextField()
    specialty = models.CharField(max_length = 100)
    degree = models.CharField(max_length = 100)
    def __str__(self):
      return self.user.username 

class Comment(models.Model):
   
   doctor = models.ForeignKey(Doctor , on_delete = models.CASCADE)
   user = models.ForeignKey('accounts.User', on_delete = models.CASCADE)
   text = models.TextField()
   created_at = models.DateTimeField(auto_now_add = True)
