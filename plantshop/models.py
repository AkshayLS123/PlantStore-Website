from django.db import models
from django.contrib.auth.models import User
from django.conf import settings

class UserApp(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    name=models.CharField(max_length=100)

    


class Items(models.Model):
    
    name=models.CharField(max_length=100)
    img=models.ImageField(upload_to='pics')
    desc=models.TextField()
    price=models.IntegerField()

    def __str__(self):
        return self.name

class CartItem(models.Model):
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    name = models.CharField(max_length=100,default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2,default=1)
    quantity = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} of {self.item.name}"


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True,blank=True)
    name = models.CharField(max_length=100,default=1)
    address = models.TextField(max_length=100,default=1)

    def __str__(self):
        return f"Order {self.id} by {self.name if self.user is None else self.user.username}"





