from django.shortcuts import render
from .models import (UserProfile, Country, Director,
                     Actor, Genre, Movie, MovieLanguages,
                     Moments, Rating, Favorite, FavoriteMovie, History)
from .serializers import (UserProfileSerializer, CountrySerializer, DirectorSerializer,
                          ActorSerializer, GenreSerializer, MomentsSerializer,
                          MovieLanguagesSerializer, MovieSerializer, RatingSerializer,
                          FavoriteSerializer, FavoriteMovieSerializer, HistorySerializer)
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from .filters import MovieFilter


class UserProfileVieSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer


class CountryVieSet(viewsets.ModelViewSet):
    queryset = Country.objects.all()
    serializer_class = CountrySerializer


class DirectorVieSet(viewsets.ModelViewSet):
    queryset = Director.objects.all()
    serializer_class = DirectorSerializer


class ActorVieSet(viewsets.ModelViewSet):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializer


class GenreVieSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer


class MovieVieSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = MovieFilter

class MovieLanguagesVieSet(viewsets.ModelViewSet):
    queryset = MovieLanguages.objects.all()
    serializer_class = MovieLanguagesSerializer


class MomentsVieSet(viewsets.ModelViewSet):
    queryset = Moments.objects.all()
    serializer_class = MomentsSerializer


class RatingVieSet(viewsets.ModelViewSet):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer


class FavoriteVieSet(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializer


class FavoriteMovieVieSet(viewsets.ModelViewSet):
    queryset = FavoriteMovie.objects.all()
    serializer_class = FavoriteMovieSerializer


class HistoryVieSet(viewsets.ModelViewSet):
    queryset = History.objects.all()
    serializer_class = HistorySerializer
