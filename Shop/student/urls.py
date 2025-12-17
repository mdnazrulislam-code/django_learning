from django.urls import path, include
from .views import hello



urlpatterns =[
    path('<int:a>/<str:b>', hello, name='hello'),
]