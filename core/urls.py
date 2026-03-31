from django.urls import path
from . import views

urlpatterns = [
    path("api/news/", views.news_list, name="news-list"),
    path("api/news/<int:id>/", views.news_detail, name="news-detail"),
]