"""App-level URL routes for the heritage app."""
from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('states/', views.state_list, name='state_list'),
    path('states/<int:pk>/', views.state_detail, name='state_detail'),
    path('festivals/', views.festival_list, name='festival_list'),
    path('festivals/<int:pk>/', views.festival_detail, name='festival_detail'),
    path('art-and-dance/', views.art_list, name='art_list'),
    path('art-and-dance/<int:pk>/', views.culture_detail, name='culture_detail'),
    path('food/', views.food_list, name='food_list'),
    path('food/<int:pk>/', views.food_detail, name='food_detail'),
    path('monuments/', views.monument_list, name='monument_list'),
    path('monuments/<int:pk>/', views.monument_detail, name='monument_detail'),
    path('quiz/', views.quiz, name='quiz'),
    path('quiz/result/', views.quiz_result, name='quiz_result'),
    path('map/', views.india_map, name='india_map'),
    path('api/states/<slug:slug>/', views.state_api, name='state_api'),
    path('chatbot/', views.chatbot_api, name='chatbot_api'),
    path('contact/', views.contact, name='contact'),
    path('search/', views.search, name='search'),
]
