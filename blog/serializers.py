from rest_framework import serializers
from django.contrib.auth.models import User
from .models import BlogPost

class BlogPostSerializer(serializers.ModelSerializer):
    class Meta:
        model=BlogPost
        fields=['id','title','thumbnail','content','slug']


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['username','password']

    def create(self,validate_data):
        user=User.objects.create_user(
            username=validate_data['username'],
            password=validate_data['password'],
        )
        return user
