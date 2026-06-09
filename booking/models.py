from django.db import models
from django.contrib.auth.models import User
from movies.models import Movie


class Show(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='shows')
    show_date = models.DateField()
    show_time = models.TimeField()

    def __str__(self):
        return f"{self.movie.title} - {self.show_date} {self.show_time}"

    class Meta:
        ordering = ['show_date', 'show_time']


class Seat(models.Model):
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('booked', 'Booked'),
    ]
    show = models.ForeignKey(Show, on_delete=models.CASCADE, related_name='seats')
    seat_number = models.CharField(max_length=10)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='available')

    class Meta:
        unique_together = ('show', 'seat_number')

    def __str__(self):
        return f"{self.seat_number} - {self.status}"


class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    show = models.ForeignKey(Show, on_delete=models.CASCADE)
    seats = models.ManyToManyField(Seat)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    booking_date = models.DateTimeField(auto_now_add=True)
    booking_id = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.booking_id} - {self.user.username}"

    class Meta:
        ordering = ['-booking_date']
