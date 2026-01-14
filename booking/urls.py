from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),
    
    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    # Movies
    path('movie/<int:movie_id>/', views.movie_detail, name='movie_detail'),
    
    # Booking
    path('book/<int:show_id>/', views.book_show, name='book_show'),
    path('booking/confirmation/<int:booking_id>/', views.booking_confirmation, name='booking_confirmation'),
    path('booking/history/', views.booking_history, name='booking_history'),
    path('booking/cancel/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
]
