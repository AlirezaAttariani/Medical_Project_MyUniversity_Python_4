from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import WorkDay
from .serializers import WorkDaySerializer
from rest_framework.permissions import IsAuthenticated
from .serializers import AppointmentSerializer
from .models import Appointment
from doctors.models import Doctor
from datetime import datetime, timedelta
from rest_framework.exceptions import ValidationError
from rest_framework import status
from rest_framework.response import Response
from django.utils.dateparse import parse_date, parse_time

class DoctorWorkDaysView(APIView):

    def get(self,request,doctor_id):

        work_days = WorkDay.objects.filter(doctor_id = doctor_id)
        serializer = WorkDaySerializer(work_days, many = True)
        return Response(serializer.data)

class CreateAppointmentView(APIView): 
       permission_classes = [IsAuthenticated]
       def post(self, request):
        user = request.user
        doctor_id = request.data.get('doctor')
        date_str = request.data.get('date')
        time_str = request.data.get('time')

        date = parse_date(date_str)
        time = parse_time(time_str)

        if not date or not time:
            raise ValidationError("فرمت تاریخ یا ساعت اشتباه است")

        doctor = Doctor.objects.get(id=doctor_id)

        # ---------- 1. بررسی روز کاری پزشک ----------
        day_name = date.strftime('%A')  # Saturday, Sunday, ...

        workday = WorkDay.objects.filter(
            doctor=doctor,
            day_of_week__iexact=day_name
        ).first()

        if not workday:
            raise ValidationError("پزشک در این روز حضور ندارد")

        # ---------- 2. بررسی ساعت کاری پزشک ----------
        appointment_datetime = datetime.combine(date, time)
        start_datetime = datetime.combine(date, workday.start_time)
        end_datetime = datetime.combine(date, workday.end_time)

        if not (start_datetime <= appointment_datetime < end_datetime):
            raise ValidationError("این ساعت خارج از زمان کاری پزشک است")

        # ---------- 3. جلوگیری از تداخل نوبت‌های کاربر ----------
        appointment_end = appointment_datetime + timedelta(hours=1)

        conflict = Appointment.objects.filter(
            user=user,
            date=date
        ).filter(
            time__lt=appointment_end.time(),
            time__gte=(appointment_datetime - timedelta(hours=1)).time()
        ).exists()

        if conflict:
            raise ValidationError("شما در این بازه زمانی نوبت دارید")

        # ---------- 4. ثبت نوبت ----------
        Appointment.objects.create(
            doctor=doctor,
            user=user,
            date=date,
            time=time,
            is_taken=True
        )

        return Response({"message": "نوبت با موفقیت ثبت شد"})
           
      


class CreateWorkDayView(APIView):
     
     permission_classes = [IsAuthenticated]

     def post(self, request):
        doctor = Doctor.objects.get(user=request.user)

        # 1️⃣ حذف تمام ساعات کاری قبلی این پزشک
        WorkDay.objects.filter(doctor=doctor).delete()

        # 2️⃣ ساخت ساعت کاری جدید
        WorkDay.objects.create(
            doctor=doctor,
            day_of_week=request.data.get('day_of_week'),
            start_time=request.data.get('start_time'),
            end_time=request.data.get('end_time')
        )

        return Response({
            "message": "ساعات کاری پزشک با موفقیت بروزرسانی شد"
        })   
         

class MyAppointmentsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request) :
        appointments = Appointment.objects.filter(user = request.user)
        serializer = AppointmentSerializer(appointments , many=True)
        return Response(serializer.data)         
         

class DoctorAppoinmentsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self , request):
        doctor = Doctor.objects.get(user = request.user)
        appointments = Appointment.objects.filter(doctor = doctor)
        serializer = AppointmentSerializer(appointments , many=True)
        return Response(serializer.data)


class UpdateAppointmentStatusView(APIView):
    permission_classes = [IsAuthenticated]

    def put(self , request , appointment_id):
        appointment = Appointment.objects.get(id = appointment_id)
        appointment.is_taken = request.data.get('is_taken', appointment.is_taken)
        appointment.save()
        return Response({'message':'Appointment status updated'})
