from django.urls import path
from . import views

urlpatterns = [
    path('', views.film_list, name='film_list'),
    path('advanced-search/', views.advanced_search, name='advanced_search'),
]