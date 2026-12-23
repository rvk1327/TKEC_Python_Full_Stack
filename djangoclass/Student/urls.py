from django.urls import path
from .views import *

urlpatterns=[
    path('welcome/',Homepage),
    path('studentregister/',Registerpage),
    path('studentdata/',Studentdata),
]