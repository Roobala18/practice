from django.urls import path
from . import views

urlpatterns = [
    path("demo/", views.demo, name="demo"),
    path("index/", views.index, name="index"),
]