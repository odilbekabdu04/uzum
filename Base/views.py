from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Narsalar, Category, Swiper


def splash(request):
    return render(request, "splash.html")


def home(request):
    return HttpResponse("Hello world")


def index(request):
    categories = Category.objects.all()
    swipers = Swiper.objects.all()
    return render(request, "index.html", {"categories": categories, "swipers": swipers})


def navbar(request):
    return render(request, "navbar.html")


def footer(request):
    return render(request, "footer.html")


def about(request):
    return render(request, "about.html")


def category(request, category_name):
    category = get_object_or_404(Category, name=category_name)

    narsalar = Narsalar.objects.filter(category=category)

    return render(
        request, "category.html", {"category": category, "narsalar": narsalar}
    )
