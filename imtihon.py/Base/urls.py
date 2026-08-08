from django.urls import path
from .views import index, category

urlpatterns = [
    path("index/", index, name="index"),
    path("category/<str:category_name>/", category, name="category"),
]