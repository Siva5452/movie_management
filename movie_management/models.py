from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Movie(models.Model):

    title=models.CharField(max_length=200)

    language=models.CharField(max_length=200)

    year=models.PositiveIntegerField()

    rating=models.PositiveIntegerField()

    user=models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):

        return self.title