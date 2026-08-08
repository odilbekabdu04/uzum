from django.shortcuts import render
from django.http import HttpResponse
from .models import Narsalar, Category


def splash(request):
    return render(request, "splash.html")


def about(request):
    return render(request, "about.html")


def navbar(request):
    return render(request, "navbar.html")


def footer(request):
    return render(request, "footer.html")


def home(request):
    return HttpResponse("Hello world")


def index(request):
    narsalar = Narsalar.objects.all()
    categories = Category.objects.all()

    return render(
        request, "index.html", {"narsalar": narsalar, "categories": categories}
    )
