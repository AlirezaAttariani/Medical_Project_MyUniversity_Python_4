from rest_framework import serializers
from .models import User
from .models import FavoriteDoctor


class RegisterSerializer(serializers.ModelSerializer):
    class Meta :
        model = User
        fields = ('username','password','phone','medical_number','role')  
        extra_kwargs = {'password':
                       {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user
           
class FavoriteDoctorSerializer(serializers.ModelSerializer):
    class Meta :
        model = FavoriteDoctor 
        fileds = '__all__'   