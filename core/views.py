from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.models import User
from movies.models import Movie, Favorite
from .forms import ContactForm, NewsletterForm
from booking.models import Booking
from django.db.models import Sum


def home(request):
    now_showing = Movie.objects.filter(is_coming_soon=False)[:6]
    coming_soon = Movie.objects.filter(is_coming_soon=True)[:6]
    featured_movies = Movie.objects.filter(featured=True)[:5]
    if not featured_movies.exists():
        featured_movies = Movie.objects.filter(is_coming_soon=False)[:5]
    favorites = []
    if request.user.is_authenticated:
        favorites = Favorite.objects.filter(user=request.user).values_list('movie_id', flat=True)
    context = {
        'now_showing': now_showing,
        'coming_soon': coming_soon,
        'featured_movies': featured_movies,
        'favorites': favorites,
    }
    return render(request, 'core/home.html', context)


def about(request):
    return render(request, 'core/about.html')


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your message has been sent. We will get back to you soon!')
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'core/contact.html', {'form': form})


def newsletter_signup(request):
    if request.method == 'POST':
        form = NewsletterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you for subscribing to our newsletter!')
        else:
            messages.error(request, 'This email is already subscribed.')
    return redirect('home')


@user_passes_test(lambda u: u.is_staff)
def admin_dashboard(request):
    total_movies = Movie.objects.count()
    total_users = User.objects.count()
    total_bookings = Booking.objects.count()
    total_revenue = Booking.objects.aggregate(total=Sum('total_price'))['total'] or 0
    recent_bookings = Booking.objects.all()[:10]
    context = {
        'total_movies': total_movies,
        'total_users': total_users,
        'total_bookings': total_bookings,
        'total_revenue': total_revenue,
        'recent_bookings': recent_bookings,
    }
    return render(request, 'admin_page/dashboard.html', context)
