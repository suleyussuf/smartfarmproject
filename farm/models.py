from django.db import models

class Livestock(models.Model):
    name = models.CharField(max_length=100)
    animal_type = models.CharField(max_length=100)
    quantity = models.IntegerField()
    date_added = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name


class Crop(models.Model):
    name = models.CharField(max_length=100)
    planted_area = models.FloatField()
    planting_date = models.DateField()
    harvest_date = models.DateField()

    def __str__(self):
        return self.name


class Worker(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name