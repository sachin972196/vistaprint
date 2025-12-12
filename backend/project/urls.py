# canva_app/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.canva_login, name="canva_login"),
    path("callback/", views.canva_callback, name="canva_callback"),

]
