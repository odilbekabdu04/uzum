from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Narsalar(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    nomi = models.CharField(max_length=200)
    img = models.ImageField(upload_to="narsalar_rasmlari/")
    narxi = models.CharField(max_length=100)
    skidkasi = models.CharField(max_length=100, blank=True, null=True)
    tavsifi = models.TextField()
    is_cheap = models.BooleanField(default=False)
    is_bazar = models.BooleanField(default=False)
    is_end = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nomi
class Swiper(models.Model):
    img = models.ImageField(upload_to="sliders/")

    def __str__(self):
        return f"Swiper {self.id}"