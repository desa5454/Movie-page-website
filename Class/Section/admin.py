from django.contrib import admin
from Section.models import Genre,Movie,Review

# Register your models here.
admin.site.register(Genre)
admin.site.register(Movie)
admin.site.register(Review)