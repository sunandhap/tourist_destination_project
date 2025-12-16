from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Destination, DestinationImage

admin.site.register(Destination)
admin.site.register(DestinationImage)
