from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from datetime import date
from .models import Movie, Favorite
from booking.models import Show


def movies_view(request):
    movies = Movie.objects.filter(is_coming_soon=False)
    query = request.GET.get('q', '')
    genre = request.GET.get('genre', '')
    language = request.GET.get('language', '')
    sort = request.GET.get('sort', '')

    if query:
        movies = movies.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(director__icontains=query) |
            Q(cast__icontains=query)
        )
    if genre:
        movies = movies.filter(genre__icontains=genre)
    if language:
        movies = movies.filter(language__icontains=language)
    if sort == 'rating':
        movies = movies.order_by('-rating')
    elif sort == 'title':
        movies = movies.order_by('title')
    else:
        movies = movies.order_by('-release_date')

    genres = Movie.objects.values_list('genre', flat=True).distinct()
    all_genres = set()
    for g in genres:
        for item in g.split('/'):
            all_genres.add(item.strip())
    all_genres = sorted(all_genres)
    languages = Movie.objects.values_list('language', flat=True).distinct()

    favorites = []
    if request.user.is_authenticated:
        favorites = Favorite.objects.filter(user=request.user).values_list('movie_id', flat=True)

    context = {
        'movies': movies,
        'genres': all_genres,
        'languages': languages,
        'favorites': favorites,
        'current_genre': genre,
        'current_language': language,
        'current_sort': sort,
        'query': query,
    }
    return render(request, 'movies/movies.html', context)


def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    shows = Show.objects.filter(movie=movie, show_date__gte=date.today()).order_by('show_date', 'show_time')
    is_favorite = False
    if request.user.is_authenticated:
        is_favorite = Favorite.objects.filter(user=request.user, movie=movie).exists()
    context = {
        'movie': movie,
        'shows': shows,
        'is_favorite': is_favorite,
    }
    return render(request, 'movies/movie_detail.html', context)


@login_required
def toggle_favorite(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    fav = Favorite.objects.filter(user=request.user, movie=movie)
    if fav.exists():
        fav.delete()
        messages.info(request, f'Removed {movie.title} from favorites.')
    else:
        Favorite.objects.create(user=request.user, movie=movie)
        messages.success(request, f'Added {movie.title} to favorites!')
    return redirect(request.META.get('HTTP_REFERER', 'movies'))
