# monolith/polls/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('question/<int:pk>/', views.question_detail, name='question_detail'),
    path('vote/<int:pk>/', views.vote, name='vote'),
    path('create/', views.create_question, name='create_question'),

]
