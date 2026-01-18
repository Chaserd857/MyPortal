from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_page, name='login'),
    path('', views.login_page),  # THIS SHOWS LOGIN ON ROOT
path('dashboard/', views.dashboard, name='dashboard'),
path('signup/', views.signup_page, name="signup"),
path('logout/', views.logout_page, name='logout'),

]
