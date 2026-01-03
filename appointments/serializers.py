from rest_framework import serializers
from .models import Appointment , WorkDay

class WorkDaySerializer(serializers.ModelSerializer):
    class Meta :
        model = WorkDay
        fields = '__all__'


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = '__all__'