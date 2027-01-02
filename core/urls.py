from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("projects/", views.projects, name="projects"),
    path("about/", views.about, name="about"),
    path("lang/<str:lang_code>/", views.set_language, name="set_language"),
]
