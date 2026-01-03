
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status 
from .models import Doctor , Comment
from .serializers import DoctorSerializer , CommentSerializer , DoctorRegisterSerializer , DoctorLoginSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate

class DoctorSearchView(APIView) :
    def get(self,request):
        city = request.GET.get('city')
        specialty = request.GET.get('specialty')
        doctors = Doctor.objects.all()

        if city :
            doctors = doctors.filter(city__icontains=city)

        if specialty :
            doctors = doctors.filter(specialty__icontains=specialty)

       
        serializer = DoctorSerializer(doctors, many=True)

        return Response(serializer.data)
               

class AddCommentView(APIView) :
    permission_classes = [IsAuthenticated]

    def post(self , request) :
        serializer = CommentSerializer(data = request.data)

        if serializer.is_valid():
            serializer.save(user = request.user)
            return Response(serializer.data , status = 201)
        return Response(serializer.errors , status = 400)


class UpdateDocrorProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def put(self , request):
        doctor = Doctor.objects.get(user = request.user)
        doctor.city = request.data.get('city',doctor.city)
        doctor.clinic_address = request.data.get('clinic_address',doctor.clinic_address)
        doctor.specialty = request.data.get('specialty',doctor.specialty)
        doctor.save()
        return Response({'message':'Doctor profile updated'})

        
class DoctorCommentsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self , request):
        try:
            doctor = Doctor.objects.get(user=request.user)
        except Doctor.DoesNotExist:
            return Response(
                {'error': 'شما پزشک نیستید یا پروفایل پزشک ندارید'},
                status=status.HTTP_403_FORBIDDEN
            )

        comments = Comment.objects.filter(doctor=doctor)
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data)
        
        

class DoctorListView(APIView):
    
    def get(self , request) :
        doctors = Doctor.objects.all()
        serializer = DoctorSerializer(doctors , many = True)
        return Response(serializer.data)


class DoctorRegisterView(APIView):
    def post(self, request):
        serializer = DoctorRegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            token = Token.objects.create(user=user)
            return Response({"token": token.key}, status=201)
        return Response(serializer.errors, status=400)


class DoctorLoginView(APIView):
    def post(self, request):
        serializer = DoctorLoginSerializer(data=request.data)
        if serializer.is_valid():
            username = serializer.validated_data['username']
            password = serializer.validated_data['password']
            user = authenticate(username=username, password=password)
            if user is not None and user.role == 'doctor':
                token, created = Token.objects.get_or_create(user=user)
                return Response({"token": token.key})
            return Response({"error": "Invalid credentials or not a doctor"}, status=400)
        return Response(serializer.errors, status=400)
