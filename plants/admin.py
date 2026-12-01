from django.contrib import admin
from .models import Plant, Comment, Country


@admin.register(Plant)
class PlantAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'is_edible', 'created_at']
    list_filter = ['category', 'is_edible', 'countries']
    search_fields = ['name']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'plant', 'created_at']


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ['name', 'flag']
    search_fields = ['name']