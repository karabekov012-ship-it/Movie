from .views import (UserProfileVieSet, CountryVieSet, DirectorVieSet, ActorVieSet, GenreVieSet,
                    MovieVieSet, MovieLanguagesVieSet, MomentsVieSet, RatingVieSet, FavoriteVieSet,
                    FavoriteMovieVieSet, HistoryVieSet )
from rest_framework import routers
from django.urls import path, include


router = routers.DefaultRouter()
router.register(r'users', UserProfileVieSet)
router.register(r'country', CountryVieSet)
router.register(r'director', DirectorVieSet)
router.register(r'actor', ActorVieSet)
router.register(r'genre', GenreVieSet)
router.register(r'movie', MovieVieSet)
router.register(r'movie_languages', MovieLanguagesVieSet)
router.register(r'moments', MomentsVieSet)
router.register(r'rating', RatingVieSet)
router.register(r'favorite', FavoriteVieSet)
router.register(r'favorite_movie', FavoriteMovieVieSet)
router.register(r'history', HistoryVieSet)



urlpatterns = [
    path('', include(router.urls))

]