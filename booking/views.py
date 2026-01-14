from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.db import transaction
from datetime import date
from .models import Movie, Show, Booking
from .forms import UserRegistrationForm, UserLoginForm, BookingForm


def home(request):
    """Home page view showing all active movies"""
    movies = Movie.objects.filter(is_active=True)
    context = {
        'movies': movies
    }
    return render(request, 'booking/home.html', context)


def movie_detail(request, movie_id):
    """Movie detail view showing movie info and available shows"""
    movie = get_object_or_404(Movie, id=movie_id, is_active=True)
    # Get future shows for this movie
    shows = Show.objects.filter(
        movie=movie,
        show_date__gte=date.today(),
        available_seats__gt=0
    ).order_by('show_date', 'show_time')
    
    context = {
        'movie': movie,
        'shows': shows
    }
    return render(request, 'booking/movie_detail.html', context)


def register(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to Movie Booking System.')
            return redirect('home')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'booking/register.html', {'form': form})


def user_login(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('home')
    else:
        form = UserLoginForm()
    
    return render(request, 'booking/login.html', {'form': form})


def user_logout(request):
    """User logout view"""
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('home')


@login_required
def book_show(request, show_id):
    """Book tickets for a show"""
    show = get_object_or_404(Show, id=show_id)
    
    # Check if show is in the future
    if show.show_date < date.today():
        messages.error(request, 'Cannot book tickets for past shows.')
        return redirect('movie_detail', movie_id=show.movie.id)
    
    # Check if seats are available
    if show.available_seats <= 0:
        messages.error(request, 'No seats available for this show.')
        return redirect('movie_detail', movie_id=show.movie.id)
    
    if request.method == 'POST':
        form = BookingForm(request.POST, show=show)
        if form.is_valid():
            number_of_seats = form.cleaned_data['number_of_seats']
            
            # Use transaction to ensure data consistency
            try:
                with transaction.atomic():
                    # Lock the show row to prevent race conditions
                    show = Show.objects.select_for_update().get(id=show_id)
                    
                    # Double-check availability
                    if number_of_seats > show.available_seats:
                        messages.error(request, f'Only {show.available_seats} seats available.')
                        return redirect('book_show', show_id=show_id)
                    
                    # Create booking
                    booking = form.save(commit=False)
                    booking.user = request.user
                    booking.show = show
                    booking.total_price = number_of_seats * show.ticket_price
                    booking.save()
                    
                    # Update available seats
                    show.available_seats -= number_of_seats
                    show.save()
                    
                    messages.success(request, 'Booking confirmed successfully!')
                    return redirect('booking_confirmation', booking_id=booking.id)
            except Exception as e:
                messages.error(request, 'An error occurred while processing your booking. Please try again.')
                return redirect('book_show', show_id=show_id)
    else:
        form = BookingForm(show=show)
    
    context = {
        'form': form,
        'show': show,
        'movie': show.movie
    }
    return render(request, 'booking/book_show.html', context)


@login_required
def booking_confirmation(request, booking_id):
    """Booking confirmation page"""
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    context = {
        'booking': booking
    }
    return render(request, 'booking/booking_confirmation.html', context)


@login_required
def booking_history(request):
    """User's booking history"""
    bookings = Booking.objects.filter(user=request.user).select_related('show__movie')
    context = {
        'bookings': bookings
    }
    return render(request, 'booking/booking_history.html', context)


@login_required
def cancel_booking(request, booking_id):
    """Cancel a booking"""
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    # Only allow cancellation if show is in the future
    if booking.show.show_date < date.today():
        messages.error(request, 'Cannot cancel booking for past shows.')
        return redirect('booking_history')
    
    # Only allow cancellation if not already cancelled
    if booking.status == 'CANCELLED':
        messages.warning(request, 'This booking is already cancelled.')
        return redirect('booking_history')
    
    if request.method == 'POST':
        with transaction.atomic():
            # Update booking status
            booking.status = 'CANCELLED'
            booking.save()
            
            # Return seats to available pool
            show = Show.objects.select_for_update().get(id=booking.show.id)
            show.available_seats += booking.number_of_seats
            show.save()
            
            messages.success(request, 'Booking cancelled successfully.')
        return redirect('booking_history')
    
    return render(request, 'booking/cancel_booking.html', {'booking': booking})
