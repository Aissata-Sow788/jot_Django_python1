from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_sites, name='sites')
]
