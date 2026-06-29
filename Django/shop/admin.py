from django.contrib import admin
from .models import Category, Course

admin.site.site_header = "Admin Panel"
admin.site.site_title = "Admin"

admin.site.register(Category)
admin.site.register(Course)
