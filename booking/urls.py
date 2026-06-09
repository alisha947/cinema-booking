from django.urls import path
from . import views

urlpatterns = [
    path('seat-booking/<int:show_id>/', views.seat_booking, name='seat_booking'),
    path('booking-success/<int:booking_id>/', views.booking_success, name='booking_success'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
]
