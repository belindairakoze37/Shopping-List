from django.db import models

# Create your models here.
class LineUp(models.Model):
    name = models.TextField() # Name: Vanessa
    position = models.TextField(max_length=10) # captain, ON, GK


class Contribution(models.Model):
    name = models.TextField()
    amount = models.IntegerField(default= 10, blank=False)
    phone = models.CharField(max_length=15)