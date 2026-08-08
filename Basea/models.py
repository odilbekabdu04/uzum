from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True, null=True)

    def str(self):
        return self.name


class Narsalar(models.Model):
    name = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='narsalar', null=True)
    img = models.ImageField(upload_to="products/")
    narxi = models.IntegerField()
    skidka = models.IntegerField(default=0)
    tavsifi = models.CharField(max_length=100)
    is_cheap = models.BooleanField(default=False)
    is_bozor = models.BooleanField(default=False)
    is_end = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.tavsifi


# class Swiper(models.Model):
#     img = models.ImageField(upload_to="sliders/")

#     def __str__(self):
#         return f"Swiper {self.id}"
