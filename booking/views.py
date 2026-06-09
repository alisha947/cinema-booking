from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from .models import Show, Seat, Booking
from movies.models import Movie
import uuid
from datetime import date


@login_required
def seat_booking(request, show_id):
    show = get_object_or_404(Show, id=show_id)
    seats = Seat.objects.filter(show=show).order_by('seat_number')

    if not seats.exists():
        rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
        for row in rows:
            for col in range(1, 13):
                seat_num = f"{row}{col}"
                Seat.objects.create(show=show, seat_number=seat_num, status='available')
        seats = Seat.objects.filter(show=show).order_by('seat_number')

    if request.method == 'POST':
        selected_seats = request.POST.get('seats', '').split(',')
        selected_seats = [s.strip() for s in selected_seats if s.strip()]
        if not selected_seats:
            messages.error(request, 'Please select at least one seat.')
            return redirect('seat_booking', show_id=show_id)

        with transaction.atomic():
            booked_seats = Seat.objects.filter(show=show, seat_number__in=selected_seats, status='booked')
            if booked_seats.exists():
                messages.error(request, f'Seats {", ".join([s.seat_number for s in booked_seats])} are already booked.')
                return redirect('seat_booking', show_id=show_id)

            seats_to_book = Seat.objects.select_for_update().filter(show=show, seat_number__in=selected_seats)
            price_per_seat = 400
            total = len(selected_seats) * price_per_seat
            booking_id = f"CIN{str(uuid.uuid4()).upper()[:8]}"

            booking = Booking.objects.create(
                user=request.user,
                movie=show.movie,
                show=show,
                total_price=total,
                booking_id=booking_id
            )
            booking.seats.set(seats_to_book)
            seats_to_book.update(status='booked')

            messages.success(request, 'Booking successful!')
            return redirect('booking_success', booking_id=booking.id)

    rows_list = []
    for row in ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']:
        row_seats = seats.filter(seat_number__startswith=row)
        rows_list.append({'row': row, 'seats': row_seats})

    context = {
        'show': show,
        'rows': rows_list,
        'price_per_seat': 400,
    }
    return render(request, 'booking/seat_booking.html', context)


@login_required
def booking_success(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    return render(request, 'booking/booking_success.html', {'booking': booking})


@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'booking/my_bookings.html', {'bookings': bookings})
