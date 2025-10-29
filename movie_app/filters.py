from django_filters import FilterSet
from .models import Movie

class MovieFilter(FilterSet):
    class Meta:
        model = Movie
        fields = {
            'movie_name': ['exact'],
            'year': ['gt', 'lt'],
            'country': ['exact'],
            'director': ['exact'],
            'actor': ['exact'],
            'genre': ['exact'],
            'types': ['exact'],
            'movie_time': ['gt', 'lt'],
            'status': ['exact']

        }