from django.contrib import admin
from .models import Movie, Favorite, Contact, Newsletter


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title', 'genre', 'language', 'rating', 'release_date', 'is_coming_soon', 'featured']
    list_filter = ['genre', 'language', 'is_coming_soon', 'featured']
    search_fields = ['title', 'director', 'cast']
    ordering = ['-release_date']


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ['user', 'movie', 'created_at']


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_at']


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    list_display = ['email', 'created_at']
