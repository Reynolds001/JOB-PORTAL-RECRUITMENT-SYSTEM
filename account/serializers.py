from rest_framework import serializers 
from django.contrib.auth.models import User #django's built-in user model

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=('username', 'email','password')

        def create(self,data):
            return User.objects.create_user(**data) # create_user automatically hashes the password.
                   