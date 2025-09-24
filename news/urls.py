from django.urls import path

from .views import (HomeView, NewsByCategoryView, NewsDetailView, SaveCommentView,
                    CreateNewsView, update_news, delete_news, ProfileView)


urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('category/<int:category_id>/', NewsByCategoryView.as_view(), name="news_by_category"),
    path('news/add/', CreateNewsView.as_view(), name='add_news'),
    path('news/<int:news_id>/', NewsDetailView.as_view(), name='news_detail'),
    path('news/<int:pk>/update/', update_news, name="update_news"),
    path('news/<int:pk>/delete/', delete_news, name="delete_news"),
    path('news/comment/add/<int:news_id>/', SaveCommentView.as_view(), name='add_comment'),

    path('profile/<str:username>/', ProfileView.as_view(), name="profile"),
]