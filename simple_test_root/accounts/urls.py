from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='logged_out'), name='logout'),
    path('logged_out/', views.logged_out, name='logged_out'),
    path('profile/', views.profile, name='profile'),
]
