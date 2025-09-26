from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.category_name


class Product(models.Model):
    product_name = models.CharField(max_length=64)
    price = models.PositiveIntegerField()
    description = models.TextField()
    phone_number = PhoneNumberField()
    product_type = models.BooleanField()
    category_date = models.DateField(auto_now_add=True)
    image = models.ImageField(upload_to='product_images/')

    def __str__(self):
        return self.product_name

