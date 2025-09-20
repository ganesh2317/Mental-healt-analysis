from django.urls import path
from . import views

urlpatterns = [
    path("chat/", views.future_you_chat, name="future_you_chat"),
]
