from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('reservation/', views.reserver, name='reservation'),
    path('merci/', views.merci, name='merci'),
    path('apropos/', views.apropos, name='apropos'),
    path('services/', views.services, name='services'),
    path('contact/', views.contact, name='contact'),
    path('confirmation/', views.confirmation, name='confirmation'),
]