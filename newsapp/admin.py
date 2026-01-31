from django.contrib import admin
from newsapp.models import Category, Post

# Register your models here.
admin.site.register([Category, Post])