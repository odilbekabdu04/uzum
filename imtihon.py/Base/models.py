from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)
    img = models.ImageField(upload_to='swipers/', null=True, blank=True)
    def __str__(self):
        return self.name


class Olcha(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    img = models.ImageField(upload_to='swipers/', null=True, blank=True)
    name = models.CharField(max_length=100)
    narx = models.CharField(max_length=100)
    eskinarh = models.CharField(max_length=100, )
    oyiga = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Olchalar(models.Model):
    img = models.ImageField(upload_to='swipers/', null=True, blank=True)
    name = models.CharField(max_length=100)
    narx = models.CharField(max_length=100)
    eskinarh = models.CharField(max_length=100, )
    oyiga = models.CharField(max_length=100)

    def __str__(self):
        return self.name
class Swiper(models.Model):
    img = models.ImageField(upload_to='swipers/')
    
    def __str__(self):
        return f"Swiper {self.id}"
