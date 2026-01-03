from django.urls import path
from .views import DoctorWorkDaysView
from .views import CreateAppointmentView
from .views import CreateWorkDayView
from .views import MyAppointmentsView , DoctorAppoinmentsView , UpdateAppointmentStatusView


urlpatterns = [
    path('doctor/<int:doctor_id>/workdays/',
         DoctorWorkDaysView.as_view()),

    path('create/',
         CreateAppointmentView.as_view()),   

    path('workday/create/',
         CreateWorkDayView.as_view()),

     path('my/',
          MyAppointmentsView.as_view()),    

     path('doctor/my/', 
          DoctorAppoinmentsView.as_view()),   

     path('update/<int:appointment_id>/',
          UpdateAppointmentStatusView.as_view())            
]