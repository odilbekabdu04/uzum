from django.urls import path
from .views import about, index, splash


urlpatterns = [
    path("index/", index, name="index"),
    path("", splash, name="splash"),
    path("about/", about, name="about"),
    path("navbar/", navbar, name="navbar"),
    path("footer/", footer, name="footer"),
    path("categories/", categories, name="categories"),
]
