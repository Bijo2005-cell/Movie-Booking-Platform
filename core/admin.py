from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Movie, Theater, Screen, Show, Seat, Booking

# Custom User Admin
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'role', 'is_staff')
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('role', 'phone_number')}),
    )

admin.site.register(User, CustomUserAdmin)
admin.site.register(Movie)
admin.site.register(Theater)
admin.site.register(Screen)
admin.site.register(Show)
admin.site.register(Seat)
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'get_movie', 'get_time', 'get_screen', 'status', 'total_amount')
    list_filter = ('status', 'booked_at')
    
    def get_movie(self, obj):
        return obj.show.movie.title
    get_movie.short_description = 'Movie'
    
    def get_time(self, obj):
        return obj.show.show_time
    get_time.short_description = 'Time'

    def get_screen(self, obj):
        return f"{obj.show.screen.name} ({obj.show.screen.theater.name})"
    get_screen.short_description = 'Screen'

