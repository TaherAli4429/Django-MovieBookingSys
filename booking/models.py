from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator


class Movie(models.Model):
    """Model representing a movie"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    duration = models.IntegerField(help_text="Duration in minutes", validators=[MinValueValidator(1)])
    poster = models.ImageField(upload_to='movie_posters/', blank=True, null=True)
    release_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-release_date']

    def __str__(self):
        return self.title


class Show(models.Model):
    """Model representing a movie show/screening"""
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='shows')
    show_date = models.DateField()
    show_time = models.TimeField()
    total_seats = models.IntegerField(validators=[MinValueValidator(1)])
    available_seats = models.IntegerField(validators=[MinValueValidator(0)])
    ticket_price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['show_date', 'show_time']
        unique_together = ['movie', 'show_date', 'show_time']

    def __str__(self):
        return f"{self.movie.title} - {self.show_date} {self.show_time}"

    def save(self, *args, **kwargs):
        # Set available_seats to total_seats on first save if not set
        if not self.pk and self.available_seats is None:
            self.available_seats = self.total_seats
        super().save(*args, **kwargs)


class Booking(models.Model):
    """Model representing a ticket booking"""
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('CONFIRMED', 'Confirmed'),
        ('CANCELLED', 'Cancelled'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    show = models.ForeignKey(Show, on_delete=models.CASCADE, related_name='bookings')
    number_of_seats = models.IntegerField(validators=[MinValueValidator(1)])
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='CONFIRMED')
    booking_date = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-booking_date']

    def __str__(self):
        return f"Booking #{self.id} - {self.user.username} - {self.show.movie.title}"

    def save(self, *args, **kwargs):
        # Calculate total price
        if not self.total_price:
            self.total_price = self.number_of_seats * self.show.ticket_price
        super().save(*args, **kwargs)
