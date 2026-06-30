from django.urls import path
from .views import mock_login

urlpatterns = [
    path("login/", mock_login, name="mock-login"),
]