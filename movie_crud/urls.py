"""
URL configuration for movie_crud project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from movie_management.views import SignupView
from rest_framework.authtoken.views import ObtainAuthToken
from movie_management.views import MovieListCreateView
from movie_management.views import MovieRetrieveUpdateDeleteView

urlpatterns = [
    path('admin/', admin.site.urls),

    #register
    path("signup/register/",SignupView.as_view()),
    path("movies/",MovieListCreateView.as_view()),
    path("movie/<int:pk>/",MovieRetrieveUpdateDeleteView.as_view()),

    #token
    path("token/",ObtainAuthToken.as_view()),
]
