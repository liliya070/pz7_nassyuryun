from django.shortcuts import render

from django.shortcuts import render
from .models import Film


def film_list(request):
    films = Film.objects.all()

    search = request.GET.get('search', '')
    if search:
        films = films.filter(title__icontains=search) | films.filter(director__icontains=search)

    return render(request, 'film_list.html', {'films': films, 'search': search})


def advanced_search(request):
    films = Film.objects.all()

    title = request.GET.get('title', '')
    director = request.GET.get('director', '')
    genre = request.GET.get('genre', '')
    min_year = request.GET.get('min_year', '')
    max_year = request.GET.get('max_year', '')

    if title:
        films = films.filter(title__icontains=title)
    if director:
        films = films.filter(director__icontains=director)
    if genre:
        films = films.filter(genre__icontains=genre)
    if min_year:
        films = films.filter(year__gte=min_year)
    if max_year:
        films = films.filter(year__lte=max_year)

    return render(request, 'advanced_search.html', {'films': films})
