from django.urls import path
from .views import home, index, navbar, footer, about, category, splash

urlpatterns = [
    path("home/", home, name="home"),
    path("index/", index, name="index"),
    path("navbar/", navbar, name="navbar"),
    path("footer/", footer, name="footer"),
    path("about/", about, name="about"),
    path("category/<str:category_name>/", category, name="category"),
    path("", splash, name="splash"),
]