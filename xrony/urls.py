from django.urls import path 
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('room/<str:pk>/', views.room, name='room'),
    path('create-room/', views.createRoom, name ='create-room'),
    path('update-room/<str:pk>/', views.updateRoom, name ='update-room'),
    path('profile/<str:pk>/', views.userProfile, name='profile-page'),
    path('delete-room/<str:pk>/', views.deleteRoom, name ='delete-room'),
    path('delete-message/<str:pk>/', views.deleteMessage, name ='delete-message'),
    path('login-page/', views.loginPage, name='login-page'),
    path('log-out/', views.logoutSec, name='log-out'),
    path('registration/', views.registrations, name='registration'),
]
