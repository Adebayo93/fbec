from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("news/", views.blog_list, name="blog_list"),
]

from django.urls import path
from . import views
