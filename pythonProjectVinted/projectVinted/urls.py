from django.urls import path
from . import views

urlpatterns = [
    path('projectVinted/', views.projectVinted, name="projectVinted")
]