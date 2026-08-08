from django.shortcuts import render, get_object_or_404
from .models import Olcha, Category, Swiper, Olchalar


def index(request):
    categories = Category.objects.all()
    swipers = Swiper.objects.all()
    olma = Olchalar.objects.all()
    return render(request, "index.html", {"categories": categories, "swipers": swipers, "olma": olma })


def category(request, category_name):
    category = get_object_or_404(Category, name=category_name)
    olchalar = Olcha.objects.filter(category=category)
    return render(request, "category.html", {"category": category, "olchalar": olchalar})