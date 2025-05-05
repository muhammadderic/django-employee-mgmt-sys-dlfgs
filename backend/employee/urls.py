from django.urls import path
from .views import home
from .views import create_employee

urlpatterns = [
    path('', home, name="home"),
    path('create/', create_employee, name="create"),
]