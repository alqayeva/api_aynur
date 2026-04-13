from rest_framework import serializers
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
class RegisterSerializer(serializers.Serializer):
    token = serializers.SerializerMethodField(read_only=True)
    first_name =  serializers.CharField(write_only=True)
    last_name =  serializers.CharField(write_only=True)
    email =  serializers.CharField(write_only=True)
    username =  serializers.CharField(write_only=True)
    password =  serializers.CharField(write_only=True)
    def create(self, validated_data):
        user = User.objects.create_user(**validated_data) #yuxardaki melumatlar dictionary kimi geldiyi ucun 2 * qoyub destruc edirem
        return user
    
    def get_token(self,instance):
        return Token.objects.get_or_create(user=instance)[0].key