from django.contrib import admin

# Register your models here.
from .models import Livestock, Crop, Worker

admin.site.register(Livestock)
admin.site.register(Crop)
admin.site.register(Worker)
