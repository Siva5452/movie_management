from rest_framework import serializers
from django.contrib.auth.models import User
from movie_management.models import Movie

class RegisterSerializer(serializers.ModelSerializer):

    class Meta:

        model=User

        fields=["id","username","password","email"]

    def create(self,validated_data):

        return User.objects.create_user(**validated_data)


class MovieSerializer(serializers.ModelSerializer):

    user=serializers.StringRelatedField(read_only=True)

    class Meta:

        model= Movie

        fields="__all__"

        read_only_fields=["id","user"]           