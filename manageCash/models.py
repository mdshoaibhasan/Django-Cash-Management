from django.db import models
from django.contrib.auth.models import AbstractUser

class UserModel(AbstractUser):
    
    def __str__(self):
        return self.username
    

class ProfileModel(models.Model):
    user = models.OneToOneField(UserModel, on_delete=models.CASCADE)
    name = models.CharField(null=True, blank=True, max_length=50)
    occupation = models.CharField(null=True, blank=True, max_length=50)
    address = models.CharField(null=True, blank=True, max_length=50)
    image = models.ImageField( upload_to='profile/', null=True)

    def __str__(self):
        return self.name or self.user.username
    
    
class AddCashModel(models.Model):
    user = models.ForeignKey(UserModel, on_delete=models.CASCADE)
    source = models.CharField(max_length=50, null=True, blank=True)

    datetime = models.DateTimeField(auto_now_add=True) 

    amount = models.FloatField()
    description = models.CharField(max_length=200, null=True, blank=True)

    def __str__(self):
        return self.source or "Cash"

class ExpenseModel(models.Model):
    user = models.ForeignKey(UserModel, on_delete=models.CASCADE)

    datetime = models.DateTimeField(auto_now_add=True)  # FIXED

    amount = models.FloatField()
    description = models.CharField(max_length=200, null=True, blank=True)

    def __str__(self):
        return self.description or "Expense"

