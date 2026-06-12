from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home-page'),
    path('login/', views.login_page, name='login-page'),
    path('register/', views.register_page, name='register-page'),
    path('signup/', views.signup, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path('login_view/', views.login_view, name='login'),
]   
