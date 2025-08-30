from django.urls import path
from . import views
from .views import chat_api

urlpatterns = [
    path('chat/', views.chat_view, name='chat'),
    path('chat-api/', views.chat_api, name='chat_api'),
]

