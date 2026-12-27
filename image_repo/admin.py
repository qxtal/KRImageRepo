from django.contrib import admin

# Register your models here.
from .models import Image, Flags

admin.site.register(Image)
admin.site.register(Flags)