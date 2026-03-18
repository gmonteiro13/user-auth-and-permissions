from . import views
from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.home, name='home'),
    path('signup/', views.sign_up, name='signup'),
    path('create-post/', views.create_post, name='create-post'),
    path('api/token/', obtain_auth_token, name='api_token_auth'),
    path('api/posts/', views.PostListAPIView.as_view(), name='api_posts'),
]