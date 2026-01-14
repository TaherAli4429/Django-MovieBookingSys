from django.contrib import admin
from .models import Movie, Show, Booking


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    """Admin interface for Movie model"""
    list_display = ['title', 'duration', 'release_date', 'is_active', 'created_at']
    list_filter = ['is_active', 'release_date']
    search_fields = ['title', 'description']
    list_editable = ['is_active']
    ordering = ['-release_date']
    date_hierarchy = 'release_date'
    
    fieldsets = (
        ('Movie Information', {
            'fields': ('title', 'description', 'duration', 'poster', 'release_date')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
    )


@admin.register(Show)
class ShowAdmin(admin.ModelAdmin):
    """Admin interface for Show model"""
    list_display = ['movie', 'show_date', 'show_time', 'total_seats', 'available_seats', 'ticket_price']
    list_filter = ['show_date', 'movie']
    search_fields = ['movie__title']
    ordering = ['show_date', 'show_time']
    date_hierarchy = 'show_date'
    
    fieldsets = (
        ('Show Details', {
            'fields': ('movie', 'show_date', 'show_time')
        }),
        ('Seating', {
            'fields': ('total_seats', 'available_seats')
        }),
        ('Pricing', {
            'fields': ('ticket_price',)
        }),
    )
    
    def get_readonly_fields(self, request, obj=None):
        # Make available_seats readonly when editing existing show
        if obj:
            return ['available_seats']
        return []


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    """Admin interface for Booking model"""
    list_display = ['id', 'user', 'show', 'number_of_seats', 'total_price', 'status', 'booking_date']
    list_filter = ['status', 'booking_date', 'show__show_date']
    search_fields = ['user__username', 'show__movie__title']
    readonly_fields = ['user', 'show', 'number_of_seats', 'total_price', 'booking_date']
    ordering = ['-booking_date']
    date_hierarchy = 'booking_date'
    
    fieldsets = (
        ('Booking Information', {
            'fields': ('user', 'show', 'number_of_seats', 'total_price')
        }),
        ('Status', {
            'fields': ('status',)
        }),
        ('Timestamps', {
            'fields': ('booking_date', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_readonly_fields(self, request, obj=None):
        if obj:
            return self.readonly_fields + ['updated_at']
        return self.readonly_fields
    
    def has_add_permission(self, request):
        # Prevent adding bookings through admin (should be done through website)
        return False


# Customize admin site headers
admin.site.site_header = "Movie Booking System Admin"
admin.site.site_title = "Movie Booking Admin"
admin.site.index_title = "Welcome to Movie Booking System Administration"
