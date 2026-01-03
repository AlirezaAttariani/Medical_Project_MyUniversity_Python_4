from rest_framework import serializers
from .models import Doctor , Comment , User
from django.contrib.auth import authenticate

class DoctorSerializer(serializers.ModelSerializer):
    class Meta :
        model = Doctor
        fields = '__all__'


class CommentSerializer(serializers.ModelSerializer) :
    class Meta :
        model = Comment 
        fields = '__all__'


class DoctorRegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    phone = serializers.CharField()
    medical_number = serializers.CharField()
    city = serializers.CharField()
    clinic_address = serializers.CharField()
    specialty = serializers.CharField()

    def create(self, validated_data):
        # ابتدا User بساز
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            role='doctor',
            phone=validated_data['phone'],
            medical_number=validated_data['medical_number']
        )

        # سپس رکورد Doctor بساز
        Doctor.objects.create(
            user=user,
            city=validated_data['city'],
            clinic_address=validated_data['clinic_address'],
            specialty=validated_data['specialty']
        )
        return user


class DoctorLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

