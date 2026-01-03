from django.db import models
from doctors.models import Doctor
from accounts.models import User

class WorkDay(models.Model) :
    doctor = models.ForeignKey(Doctor, on_delete = models.CASCADE)
    day_of_week = models.CharField(max_length = 20)
    start_time = models.TimeField()
    end_time = models.TimeField()

class Appointment(models.Model) :
    doctor = models.ForeignKey(Doctor , on_delete = models.CASCADE )
    user = models.ForeignKey(User , on_delete = models.CASCADE )
    date = models.DateField()
    time = models.TimeField()
    is_taken = models.BooleanField(default = False)
