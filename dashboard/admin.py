from django.contrib import admin
# from .models import Notes

# Register your models here.
from .models import Notes,Question,Questions

admin.site.register(Question)
admin.site.register(Questions)


