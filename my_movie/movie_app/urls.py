from django.urls import path,include
from rest_framework import routers
from .views import (UserProfileViewSet,CountryListAPIView,CountryDetailAPIView,DirectorListAPIView,
                    ActorListAPIView,ActorDetailAPIView,DirectorDetailAPIView,HistoryViewSet,
                    GenreListAPIView,GenreDetailAPIView,MovieListAPIView,MovieDetailAPIView,
                    MovieLanguagesViewSet,MomentsViewSet,FavoriteMovieViewSet,FavoriteViewSet,
                    RatingViewSet,RegisterView,CustomLoginView,LogoutView)


router=routers.SimpleRouter()
router.register(f'users',UserProfileViewSet,basename='users')
router.register(f'movie_lan',MovieLanguagesViewSet,basename='movie_lan')
router.register(f'moments',MomentsViewSet,basename='moments')
router.register(f'rating',RatingViewSet,basename='rating')
router.register(f'favorite',FavoriteViewSet,basename='favorite')
router.register(f'favorite_movie',FavoriteMovieViewSet,basename='favorite_movie')
router.register(f'history',HistoryViewSet,basename='history')


urlpatterns=[
    path('',include(router.urls)),
    path('register/',RegisterView.as_view(),name='register'),
    path('login/',CustomLoginView.as_view(),name='login'),
    path('logout/',LogoutView.as_view(),name='logout'),
    path('movie/',MovieListAPIView.as_view(),name='movie_list'),
    path('movie/<int:pk>',MovieDetailAPIView.as_view(),name='movie_detail'),
    path('country/',CountryListAPIView.as_view(),name='country_list'),
    path('country/<int:pk>',CountryDetailAPIView.as_view(),name='country_detail'),
    path('genre/',GenreListAPIView.as_view(),name='genre_list'),
    path('genre/<int:pk>',GenreDetailAPIView.as_view(),name='genre_detail'),
    path('actor/', ActorListAPIView.as_view(), name='actor_list'),
    path('actor/<int:pk>', ActorDetailAPIView.as_view(), name='actor_detail'),
    path('director/', DirectorListAPIView.as_view(), name='director_list'),
    path('director/<int:pk>', DirectorDetailAPIView.as_view(), name='director_detail'),



]