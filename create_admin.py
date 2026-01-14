import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'movie_booking_project.settings')
django.setup()

from django.contrib.auth.models import User

if User.objects.filter(username='admin').exists():
    print('Admin user already exists')
else:
    User.objects.create_superuser('admin', 'admin@moviebook.com', 'admin123')
    print('Admin superuser created successfully!')
    print('Username: admin')
    print('Password: admin123')
