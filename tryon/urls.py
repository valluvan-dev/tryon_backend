from django.urls import path
from .views import send_to_ai

urlpatterns = [
    path("tryon/", send_to_ai, name="send_to_ai"),
]