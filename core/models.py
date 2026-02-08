from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

# 1. User Roles
class User(AbstractUser):
    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('THEATER_OWNER', 'Theater Owner'),
        ('CUSTOMER', 'Customer'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='CUSTOMER')
    phone_number = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return self.username

# 2. Movies
class Movie(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    release_date = models.DateField()
    duration_minutes = models.IntegerField()
    language = models.CharField(max_length=50, default='Malayalam')  # Focus on Mollywood
    genre = models.CharField(max_length=100)
    poster_image = models.ImageField(upload_to='posters/', blank=True, null=True, max_length=500)
    trailer_url = models.URLField(blank=True, null=True)
    
    # Simple rating for specific feature
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)

    @property
    def img(self):
        if self.poster_image:
            try:
                return self.poster_image.url
            except ValueError:
                return str(self.poster_image)
        return ''

    def __str__(self):
        return self.title

# 3. Theaters & Screens
class Theater(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='theaters')
    name = models.CharField(max_length=255)
    city = models.CharField(max_length=100)  # e.g., Kochi, Trivandrum
    address = models.TextField()
    is_approved = models.BooleanField(default=False)  # Admin approval needed

    def __str__(self):
        return f"{self.name} - {self.city}"

class Screen(models.Model):
    theater = models.ForeignKey(Theater, on_delete=models.CASCADE, related_name='screens')
    name = models.CharField(max_length=50)  # e.g., Screen 1, Audi 2
    total_seats = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.theater.name} - {self.name}"

# 4. Shows & Bookings
class Show(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='shows')
    screen = models.ForeignKey(Screen, on_delete=models.CASCADE, related_name='shows')
    show_time = models.DateTimeField()
    price = models.DecimalField(max_digits=6, decimal_places=2, default=150.00)

    def __str__(self):
        return f"{self.movie.title} at {self.screen} ({self.show_time})"

class Seat(models.Model):
    screen = models.ForeignKey(Screen, on_delete=models.CASCADE, related_name='seats')
    row = models.CharField(max_length=5)  # A, B, C...
    number = models.IntegerField()
    seat_type = models.CharField(max_length=20, default='Standard')  # Standard, Premium, Recliner

    def __str__(self):
        return f"{self.row}{self.number} ({self.screen})"

class Booking(models.Model):
    STATUS_CHOICES = (
        ('BOOKED', 'Booked'),
        ('CANCELLED', 'Cancelled'),
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='bookings')
    show = models.ForeignKey(Show, on_delete=models.CASCADE, related_name='bookings')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='bookings', null=True, blank=True)
    seats = models.ManyToManyField(Seat, related_name='bookings')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='BOOKED')
    booked_at = models.DateTimeField(auto_now_add=True)
    date = models.DateField(null=True, blank=True)
    time = models.TimeField(null=True, blank=True)
    total_amount = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"Booking #{self.id} by {self.user.username}"

class ComingSoon(models.Model):
    title = models.CharField(max_length=255)
    date = models.CharField(max_length=100) # e.g. "May 14"
    poster_image = models.ImageField(upload_to='coming_soon/', blank=True, null=True)
    
    @property
    def img(self):
        if self.poster_image:
            try:
                return self.poster_image.url
            except ValueError:
                return str(self.poster_image)
        return ''

    def __str__(self):
        return self.title

class Offer(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    code = models.CharField(max_length=20)
    bg_class = models.CharField(max_length=50, default='bg-custom-red') # bg-custom-red, bg-custom-black
    
    def __str__(self):
        return self.title
