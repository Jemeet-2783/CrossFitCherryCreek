from django.urls import path

from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('programs/', views.programs, name='programs'),
    path('classes/', views.classes, name='classes'),
    path('trainers/', views.trainers, name='trainers'),
    path('contact/', views.contact, name='contact'),
]
