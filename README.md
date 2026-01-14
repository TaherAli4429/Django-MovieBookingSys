# Movie Booking System

A complete movie booking system built with Django, following the MVT (Model-View-Template) architecture.

## Features

### User Side
- ✅ User registration, login, and logout
- ✅ View list of movies with poster, description, and duration
- ✅ View available show timings for each movie
- ✅ Select number of seats and book tickets
- ✅ Booking confirmation page
- ✅ Booking history page
- ✅ Cancel bookings (for future shows)
- ✅ Seat availability logic (count-based)

### Admin Side
- ✅ Admin login using Django admin panel
- ✅ Add, update, delete movies
- ✅ Add show timings and ticket prices
- ✅ View all user bookings
- ✅ Manage booking status

## Technical Stack

- **Backend**: Python 3.x, Django 4.2
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, Bootstrap 5.3
- **Architecture**: MVT (Model-View-Template)

## Project Structure

```
movie_booking_project/
│
├── movie_booking_project/          # Project settings
│   ├── __init__.py
│   ├── settings.py                 # Django settings
│   ├── urls.py                     # Main URL configuration
│   ├── wsgi.py
│   └── asgi.py
│
├── booking/                        # Main application
│   ├── migrations/                 # Database migrations
│   ├── templates/booking/          # HTML templates
│   │   ├── base.html              # Base template
│   │   ├── home.html              # Home page
│   │   ├── movie_detail.html     # Movie details & shows
│   │   ├── register.html          # User registration
│   │   ├── login.html             # User login
│   │   ├── book_show.html         # Booking form
│   │   ├── booking_confirmation.html
│   │   ├── booking_history.html
│   │   └── cancel_booking.html
│   │
│   ├── __init__.py
│   ├── models.py                   # Database models
│   ├── views.py                    # View functions
│   ├── urls.py                     # App URL patterns
│   ├── forms.py                    # Django forms
│   ├── admin.py                    # Admin configuration
│   ├── apps.py
│   └── tests.py
│
├── media/                          # User uploaded files (movie posters)
├── static/                         # Static files (CSS, JS, images)
├── db.sqlite3                      # SQLite database
├── manage.py                       # Django management script
└── requirements.txt                # Python dependencies
```

## Database Models

### 1. Movie
- title
- description
- duration (in minutes)
- poster (image)
- release_date
- is_active (boolean)

### 2. Show
- movie (ForeignKey to Movie)
- show_date
- show_time
- total_seats
- available_seats
- ticket_price

### 3. Booking
- user (ForeignKey to User)
- show (ForeignKey to Show)
- number_of_seats
- total_price
- status (PENDING/CONFIRMED/CANCELLED)
- booking_date

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Navigate to Project Directory
```bash
cd "d:\Movie booking system\movie_booking_project"
```

### Step 2: Create Virtual Environment (Recommended)
```bash
python -m venv venv
```

### Step 3: Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 5: Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

### Step 7: Create Media Directory
```bash
mkdir media
mkdir media\movie_posters
```

### Step 8: Run Development Server
```bash
python manage.py runserver
```

The application will be available at: **http://127.0.0.1:8000/**

## Usage

### For Users:
1. **Register**: Navigate to http://127.0.0.1:8000/register/
2. **Login**: Navigate to http://127.0.0.1:8000/login/
3. **Browse Movies**: View all available movies on the home page
4. **Book Tickets**: Click on a movie → Select show → Choose seats → Confirm booking
5. **View Bookings**: Access your booking history from the navigation menu
6. **Cancel Booking**: Cancel future bookings from booking history

### For Admins:
1. **Access Admin Panel**: Navigate to http://127.0.0.1:8000/admin/
2. **Login**: Use the superuser credentials created earlier
3. **Add Movies**: 
   - Go to Movies section
   - Click "Add Movie"
   - Fill in title, description, duration, upload poster, set release date
4. **Add Shows**:
   - Go to Shows section
   - Click "Add Show"
   - Select movie, date, time, seats, and ticket price
5. **View Bookings**: Monitor all user bookings in the Bookings section

## Features Implemented

### Basic Features:
- ✅ User authentication (registration, login, logout)
- ✅ Movie listing with details
- ✅ Show timings display
- ✅ Seat booking functionality
- ✅ Booking confirmation
- ✅ Admin CRUD operations for movies and shows

### Extra Features:
- ✅ **Seat Availability Logic**: Real-time seat tracking with atomic transactions
- ✅ **Booking History**: Users can view all their past and upcoming bookings
- ✅ **Booking Cancellation**: Users can cancel future bookings
- ✅ **Form Validations**: 
  - Prevent booking more seats than available
  - Prevent booking past shows
  - Email validation in registration
  - Password strength validation
- ✅ **Responsive Design**: Bootstrap-based responsive UI
- ✅ **Status Tracking**: Booking status (Confirmed/Cancelled)
- ✅ **Transaction Safety**: Database transactions to prevent race conditions

## Key URLs

| Page | URL |
|------|-----|
| Home | http://127.0.0.1:8000/ |
| Register | http://127.0.0.1:8000/register/ |
| Login | http://127.0.0.1:8000/login/ |
| Admin Panel | http://127.0.0.1:8000/admin/ |
| Booking History | http://127.0.0.1:8000/booking/history/ |

## Security Features

- CSRF protection on all forms
- Password hashing using Django's built-in system
- Login required decorators for protected views
- Transaction locking to prevent race conditions in bookings
- User-specific booking access (users can only view/cancel their own bookings)

## Troubleshooting

### Issue: Module not found
**Solution**: Make sure you've activated the virtual environment and installed all dependencies.

### Issue: Database errors
**Solution**: Run migrations again:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Issue: Static files not loading
**Solution**: In development, Django serves static files automatically. Make sure DEBUG=True in settings.py.

### Issue: Image uploads not working
**Solution**: Ensure the media directory exists and check MEDIA_ROOT in settings.py.

## Testing the Application

1. Create a superuser and login to admin panel
2. Add at least 2-3 movies with different details
3. Add multiple shows for each movie (different dates/times)
4. Register as a regular user
5. Book tickets for different shows
6. View booking history
7. Try cancelling a booking
8. Verify seat availability updates correctly

## Future Enhancements

- Payment gateway integration
- Email confirmation for bookings
- QR code generation for tickets
- Seat layout selection (visual seat map)
- Reviews and ratings for movies
- Search and filter functionality
- Movie categories/genres
- Advanced admin dashboard with analytics

## License

This project is created for educational purposes.

## Contact

For questions or issues, please create an issue in the repository.

---

**Developed with Django MVT Architecture**
