from django.urls import path
from . import views

urlpatterns = [
    path("unmotivational/", views.unmotivational_view, name="unmotivational"),
]
