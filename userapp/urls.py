from . import views as vw
from django.urls import path

urlpatterns = [
    path("", vw.user_home_page, name="home"),
]