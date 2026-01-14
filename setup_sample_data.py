"""
Quick setup script to initialize the database and create sample data.
Run this after migrations to populate the database with sample movies and shows.
"""

import os
import django
from datetime import date, time, timedelta

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'movie_booking_project.settings')
django.setup()

from booking.models import Movie, Show
from django.contrib.auth.models import User

def create_sample_data():
    """Create sample movies and shows"""
    
    print("Creating sample data...")
    
    # Create sample movies
    movies_data = [
        {
            'title': 'The Matrix Reloaded',
            'description': 'Neo and his allies race against time before the machines discover the city of Zion and destroy it. While seeking the truth about the Matrix, Neo must save Trinity from a dark fate within his dreams.',
            'duration': 138,
            'release_date': date(2024, 1, 15),
        },
        {
            'title': 'Inception',
            'description': 'A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O., but his tragic past may doom the project and his team to disaster.',
            'duration': 148,
            'release_date': date(2024, 2, 1),
        },
        {
            'title': 'Interstellar',
            'description': 'A team of explorers travel through a wormhole in space in an attempt to ensure humanity\'s survival.',
            'duration': 169,
            'release_date': date(2024, 3, 10),
        },
    ]
    
    movies = []
    for movie_data in movies_data:
        movie, created = Movie.objects.get_or_create(
            title=movie_data['title'],
            defaults=movie_data
        )
        movies.append(movie)
        if created:
            print(f"✓ Created movie: {movie.title}")
        else:
            print(f"  Movie already exists: {movie.title}")
    
    # Create sample shows
    today = date.today()
    
    show_times = [time(10, 0), time(14, 0), time(18, 0), time(21, 0)]
    
    for movie in movies:
        for day_offset in range(7):  # Create shows for next 7 days
            show_date = today + timedelta(days=day_offset)
            for show_time in show_times:
                show, created = Show.objects.get_or_create(
                    movie=movie,
                    show_date=show_date,
                    show_time=show_time,
                    defaults={
                        'total_seats': 100,
                        'available_seats': 100,
                        'ticket_price': 12.50,
                    }
                )
                if created:
                    print(f"✓ Created show: {movie.title} on {show_date} at {show_time}")
    
    print("\n✓ Sample data created successfully!")
    print(f"  Total movies: {Movie.objects.count()}")
    print(f"  Total shows: {Show.objects.count()}")
    print("\nYou can now:")
    print("  1. Run the server: python manage.py runserver")
    print("  2. Visit http://127.0.0.1:8000/")
    print("  3. Login to admin: http://127.0.0.1:8000/admin/")

if __name__ == '__main__':
    create_sample_data()
