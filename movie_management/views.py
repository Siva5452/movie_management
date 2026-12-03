from django.shortcuts import render
from rest_framework.views import APIView
from movie_management.serializers import MovieSerializer,RegisterSerializer
from rest_framework.response import Response
from rest_framework.generics import ListAPIView,CreateAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework import authentication,permissions
from movie_management.models import Movie
from movie_management.permissions import IsAdminUser

# Create your views here.
class SignupView(APIView):

    def post(self,request):

        form_data=request.data

        serializer_instance=RegisterSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(serializer_instance.data)


        else:

            return Response(serializer_instance.errors)

class MovieListCreateView(ListAPIView,CreateAPIView):

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[IsAdminUser]

    serializer_class=MovieSerializer

    queryset=Movie.objects.all()

    def perform_create(self,serializer):

        serializer.save(user=self.request.user)

class MovieRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[IsAdminUser]

    serializer_class=MovieSerializer 

    queryset=Movie.objects.all()       



               