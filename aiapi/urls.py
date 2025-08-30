from django.urls import path
from . import views

urlpatterns = [
    path('ask/', views.ask_openai, name='ask_openai'),
]
