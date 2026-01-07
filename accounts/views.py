from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework import status
from django.contrib.auth import authenticate
from .serializers import RegisterSerializer
from .models import User
from rest_framework.permissions import IsAuthenticated
from .serializers import FavoriteDoctorSerializer


class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            token = Token.objects.create(user=user)
            return Response({'token': token.key}, status=201)
        return Response(serializer.errors, status=400)


class LoginView(APIView):

    def post(self, request):
        # احراز هویت کاربر 
        user = authenticate(
            username=request.data.get('username'),
            password=request.data.get('password')
        )

        if user:
             # اگر کاربر از قبل توکن داشته باشد همان را برگرداند در صورت اینکه از حسابش خروج کرده باشد
            # یک توکن جدید به آن بدهد  با استفاده از تایع 
            #get_or_create
            token , created = Token.objects.get_or_create(user=user)

            return Response({'token': token.key})
        return Response({'error': 'Invalid credentials'}, status=400)


class AddFavoriteDoctorView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self , request):
        serializer = FavoriteDoctorSerializer(data = request.data)

        if serializer.is_valid() :

            serializer.save(user = request.data)
            return Response(serializer.data , status = 201)
        return Response(serializer.errors , status = 400)
           
class UpdateProfileView(APIView) :
    permission_classes = [IsAuthenticated]

    def put(self , request):
        user = request.user 
        user.first_name = request.data.get('first_name', user.first_name)
        user.last_name = request.data.get('last_name', user.last_name)
        user.phone = request.data.get('phone', user.phone)
        user.save()
        return Response({'message' : 'Profile updated'})

class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self , request):
        request.user.auth_token.delete()
        return Response({'message' : 'Logged out'})

