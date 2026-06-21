from django.db import models
from django.contrib.auth.models import AbstractUser


class UserModel(AbstractUser):
    user_type = [
        ('admin','Admin'),
        ('Customer','Customer'),
    ]
    user_type = models.CharField(max_length=70, choices=user_type, null=True)
    
    def __str__(self):
        return self.username


class CategoryModel(models.Model):
    name= models.CharField(max_length=100, null=True)
    def __str__(self):
        return self.name
    
    
    
class ProductModel(models.Model):
    category = models.ForeignKey(CategoryModel, on_delete=models.CASCADE, null=True)
    name = models.CharField(max_length=130, null=True)
    price = models.FloatField(null=True)
    description = models.TextField( null=True)
    image = models.ImageField(upload_to='media/products' ,null=True)
    time = models.DateTimeField(auto_now=True, null=True)
    
    def __str__(self):
        return self.name


    
    
class OrderModel(models.Model):
    status = [
        ('pending','pending'),
        ('processing','Processing'),
        ('completed','Completed'),
    ]
    user = models.ForeignKey(UserModel, on_delete=models.CASCADE, null=True)
    product = models.ForeignKey(ProductModel, on_delete=models.CASCADE, null=True)
    total = models.FloatField(null=True)
    quantity = models.IntegerField(null=True)
    status = models.CharField(max_length=120, choices=status, null=True)
    time = models.DateTimeField(auto_now=True, null=True)
    
    def __str__(self):
        return self.product.name





# Create your models here.
