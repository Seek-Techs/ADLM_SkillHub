from django.urls import path
from django.urls import path
from .views import chatbot_response, recommendation_response

urlpatterns = [
    path('chat/', chatbot_response, name='chatbot_response'),
    path('recommend/', recommendation_response, name='recommendation_response'),
]

