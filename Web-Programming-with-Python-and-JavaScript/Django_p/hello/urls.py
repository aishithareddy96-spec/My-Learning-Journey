

from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"), #it is good to add name to path.
    path("brain", views.brain, name = "brain"),
    path("<str:name>", views.greet, name = "Greet")
]