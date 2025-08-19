from django.db import models

# Create your models here.
class NewProduct(models.Model):
    category = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    rating = models.IntegerField()
    discount = models.IntegerField(default=0)  # percentage discount
    image = models.ImageField(upload_to='products/')
    state = models.IntegerField(default=0)  # 0 for new, 1 for hot, 2 for best