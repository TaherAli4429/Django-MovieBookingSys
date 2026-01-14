import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'movie_booking_project.settings')
django.setup()

from booking.models import Movie
from PIL import Image, ImageDraw, ImageFont
import os

# Create media/movie_posters directory if it doesn't exist
poster_dir = 'media/movie_posters'
os.makedirs(poster_dir, exist_ok=True)

# Create simple colored posters for each movie
movies_colors = [
    ('Interstellar', (41, 128, 185)),  # Blue
    ('Inception', (231, 76, 60)),      # Red
    ('The Matrix Reloaded', (46, 204, 113))  # Green
]

for movie_title, color in movies_colors:
    # Create a 300x450 image (poster size)
    img = Image.new('RGB', (300, 450), color=color)
    draw = ImageDraw.Draw(img)
    
    # Add movie title text
    try:
        # Try to use a nice font
        font = ImageFont.truetype("arial.ttf", 30)
    except:
        # Fallback to default font
        font = ImageFont.load_default()
    
    # Add text in white
    text = movie_title
    
    # Get text bounding box for centering
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    position = ((300 - text_width) // 2, 200)
    
    # Draw text with shadow for better visibility
    draw.text((position[0]+2, position[1]+2), text, fill=(0, 0, 0), font=font)
    draw.text(position, text, fill=(255, 255, 255), font=font)
    
    # Save the image
    filename = f"{movie_title.lower().replace(' ', '_')}.jpg"
    filepath = os.path.join(poster_dir, filename)
    img.save(filepath)
    
    # Update the movie in database
    try:
        movie = Movie.objects.get(title=movie_title)
        movie.poster = f'movie_posters/{filename}'
        movie.save()
        print(f'✓ Created and assigned poster for: {movie_title}')
    except Movie.DoesNotExist:
        print(f'✗ Movie not found: {movie_title}')

print('\n✓ All posters created successfully!')
print('Refresh your browser to see the posters!')
