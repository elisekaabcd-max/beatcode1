from django.urls import path
from . import views

urlpatterns = [
    path('', views.MainPage.as_view(), name='buy'),
    path('sell/', views.AboutPage.as_view(), name='sell')
]