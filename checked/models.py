from django.db import models

class form(models.Model):
    Name = models.CharField(max_length=20)
    Age = models.IntegerField()
    Gender = models.CharField(max_length=10)
    Captcha = models.CharField(max_length=20)
    
# Create your models here.
