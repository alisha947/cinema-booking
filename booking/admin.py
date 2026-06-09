from django.contrib import admin
from .models import Show, Seat, Booking


class SeatInline(admin.TabularInline):
    model = Seat
    extra = 12


@admin.register(Show)
class ShowAdmin(admin.ModelAdmin):
    list_display = ['movie', 'show_date', 'show_time']
    list_filter = ['show_date', 'movie']
    inlines = [SeatInline]


@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ['show', 'seat_number', 'status']
    list_filter = ['status', 'show__movie']


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['booking_id', 'user', 'movie', 'show', 'total_price', 'booking_date']
    list_filter = ['booking_date', 'movie']
    search_fields = ['booking_id', 'user__username']
