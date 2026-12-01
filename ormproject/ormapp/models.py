from django.db import models
from django.contrib import admin

class car(models.Model):
    Brand=models.CharField(max_length=50)
    Model=models.CharField(max_length=50)
    Price=models.IntegerField()
    Year=models.DateField()
    Color=models.CharField(max_length=25)
    Fuel_type=models.CharField(max_length=25)
    Transmission=models.CharField(max_length=30)



class caradmin(admin.ModelAdmin):
    list_display=['Brand','Model','Price','Year','Color','Fuel_type','Transmission']