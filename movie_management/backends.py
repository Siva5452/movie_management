from django.contrib.auth.backends import BaseBackend
from django.contrib.auth.models import User

class EmailBackend(BaseBackend):

    def authenticate(self,request,email=None,password=None,**kwargs):

        try:

            user_object=User.objects.get(email=email)

            if user_object.check_password(password):

                return object

            else:

                return None

        except:

            return None            