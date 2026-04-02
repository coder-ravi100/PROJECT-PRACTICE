from django.urls import path
from . import views 

urlpatterns = [
    path('Home/', views.dashboard, name='dashboard'),
]
