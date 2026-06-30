from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import RegisterView, UserViewSet, login_view

router = DefaultRouter()
router.register("users", UserViewSet, basename="user")

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login", login_view, name="login"),
    *router.urls,
]