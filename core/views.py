from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegistrationForm

def home(request):
    hero_slides = [
        {
            'title': 'SPIDER-MAN: ACROSS THE SPIDER-VERSE',
            'category': 'ANIMATION',
            'image': 'https://image.tmdb.org/t/p/original/4HodYYKEIsGOdinkGi2Ucz6X9i0.jpg',
            'rating': '9.0',
            'bg_style': "background-image: url('https://image.tmdb.org/t/p/original/4HodYYKEIsGOdinkGi2Ucz6X9i0.jpg');"
        },
        {
            'title': 'OPPENHEIMER',
            'category': 'BIOGRAPHY',
            'image': 'https://image.tmdb.org/t/p/original/fm6KqXpk3M2HVveHwCrBSSBaO0V.jpg',
            'rating': '8.9',
            'bg_style': "background-image: url('https://image.tmdb.org/t/p/original/fm6KqXpk3M2HVveHwCrBSSBaO0V.jpg');"
        },
        {
            'title': 'LEO',
            'category': 'ACTION',
            'image': 'https://image.tmdb.org/t/p/original/pEFRzXtLmxYNjGd0XqJDHPDFKB2.jpg',
            'rating': '7.8',
            'bg_style': "background-image: url('https://image.tmdb.org/t/p/original/pEFRzXtLmxYNjGd0XqJDHPDFKB2.jpg');"
        }
    ]

    # NOW SHOWING: Fetch from DB (Limit 4)
    movies = Movie.objects.all().order_by('-release_date')[:4]

    # COMING SOON: Fetch from DB (Limit 6)
    coming_soon = ComingSoon.objects.all().order_by('?')[:6]
    
    # THEATERS: For Booking Bar
    theaters = Theater.objects.filter(is_approved=True)

    experiences = [
        {'title': 'IMAX WITH LASER', 'desc': 'Crystal clear images and precision audio.', 'icon': 'fa-film'},
        {'title': '4DX EXTREME', 'desc': 'Motion seats, wind, fog, and scents.', 'icon': 'fa-wind'},
        {'title': 'GOLD CLASS', 'desc': 'Recliner seats with gourmet dining.', 'icon': 'fa-wine-glass'},
    ]

    offers = Offer.objects.all()

    context = { 
        'hero_slides': hero_slides, 
        'movies': movies,
        'coming_soon': coming_soon,
        'theaters': theaters,
        'experiences': experiences,
        'offers': offers
    }
    return render(request, 'home.html', context)

def movie_detail(request, movie_id):
    context = {
        'movie_id': movie_id,
        'title': 'Sample Movie',
        'description': 'This is a sample movie description.',
         'rating': 8.5
    }
    return render(request, 'movie_detail.html', context)

def seat_selection(request, show_id):
    return render(request, 'seat_selection.html', {'show_id': show_id})

from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm

from django.contrib import messages

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        try:
            # Find user by email
            user_obj = User.objects.get(email=email)
            # Authenticate using the username found
            user = authenticate(username=user_obj.username, password=password)
            
            if user is not None:
                login(request, user)
                if user.role == 'ADMIN' or user.is_superuser:
                    return redirect('admin_dashboard')
                elif user.role == 'THEATER_OWNER':
                    return redirect('theater_dashboard')
                else:
                    return redirect('user')
            else:
                messages.error(request, 'Invalid email or password.')
        except User.DoesNotExist:
            messages.error(request, 'No account found with this email.')
            
    return render(request, 'login.html')

def register_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.role = 'CUSTOMER' # Ensure customer role is set
            user.save()
            login(request, user)
            return redirect('user')
    else:
        form = RegistrationForm()
    
    return render(request, 'register.html', {'form': form})

def user_view(request):
    hero_slides = [
        {
            'title': 'SPIDER-MAN: ACROSS THE SPIDER-VERSE',
            'category': 'ANIMATION',
            'image': 'https://image.tmdb.org/t/p/original/4HodYYKEIsGOdinkGi2Ucz6X9i0.jpg',
            'rating': '9.0',
            'bg_style': "background-image: url('https://image.tmdb.org/t/p/original/4HodYYKEIsGOdinkGi2Ucz6X9i0.jpg');"
        },
        {
            'title': 'OPPENHEIMER',
            'category': 'BIOGRAPHY',
            'image': 'https://image.tmdb.org/t/p/original/fm6KqXpk3M2HVveHwCrBSSBaO0V.jpg',
            'rating': '8.9',
            'bg_style': "background-image: url('https://image.tmdb.org/t/p/original/fm6KqXpk3M2HVveHwCrBSSBaO0V.jpg');"
        },
        {
            'title': 'LEO',
            'category': 'ACTION',
            'image': 'https://image.tmdb.org/t/p/original/pEFRzXtLmxYNjGd0XqJDHPDFKB2.jpg',
            'rating': '7.8',
            'bg_style': "background-image: url('https://image.tmdb.org/t/p/original/pEFRzXtLmxYNjGd0XqJDHPDFKB2.jpg');"
        }
    ]

    # NOW SHOWING: Mixed Language Selection (Limit 4)
    movies = Movie.objects.all().order_by('?')[:4]

    # COMING SOON: 6 Mixed Movies
    coming_soon = ComingSoon.objects.all().order_by('?')[:6]


    experiences = [
        {'title': 'IMAX WITH LASER', 'desc': 'Crystal clear images and precision audio.', 'icon': 'fa-film'},
        {'title': '4DX EXTREME', 'desc': 'Motion seats, wind, fog, and scents.', 'icon': 'fa-wind'},
        {'title': 'GOLD CLASS', 'desc': 'Recliner seats with gourmet dining.', 'icon': 'fa-wine-glass'},
    ]

    offers = Offer.objects.all()
    theaters = Theater.objects.filter(is_approved=True)

    context = { 
        'hero_slides': hero_slides, 
        'movies': movies,
        'coming_soon': coming_soon,
        'experiences': experiences,
        'offers': offers,
        'theaters': theaters
    }
    return render(request, 'user.html', context)

import csv
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.db.models import Sum, Count, Q
from django.http import HttpResponse
from django.utils import timezone
from .models import Movie, Theater, User, Booking, ComingSoon, Offer, Screen, Show, Seat
from .forms import MovieForm, ShowForm, ScreenForm, ComingSoonForm, TheaterForm, AdminBookingForm

def admin_dashboard_view(request):
    if not request.user.is_staff and not request.user.is_superuser:
        return redirect('home')

    # 1. Statistics
    total_users = User.objects.filter(role='CUSTOMER').count()
    total_movies = Movie.objects.count()
    total_theaters = Theater.objects.count()
    
    # Financials
    all_bookings = Booking.objects.all()
    total_revenue = all_bookings.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    total_revenue = float(total_revenue) # Ensure float for math
    tickets_sold = all_bookings.count()
        
    # Financial Breakdown (Shares) - Round to integers
    share_theater = int(total_revenue * 0.45)
    share_distributor = int(total_revenue * 0.35)
    share_tax = int(total_revenue * 0.18)  # GST
    share_platform = int(total_revenue * 0.02) # Platform/Convenience
    
    # Checksum adjustment to Net Profit
    net_profit = int(total_revenue * 0.20) 
    
    # 3. Settlement Report (Per Movie)
    settlement_report = []
    # Get recent movies or all movies that have bookings
    active_movie_ids = all_bookings.values_list('movie_id', flat=True).distinct()
    active_movies = Movie.objects.filter(id__in=active_movie_ids)
    
    for m in active_movies:
        movie_sales = all_bookings.filter(movie=m).aggregate(Sum('total_amount'))['total_amount__sum'] or 0
        movie_sales = float(movie_sales)
        
        # Logic: Distributor gets more for big movies, Theater gets share
        dist_share = int(movie_sales * 0.40)
        theater_share = int(movie_sales * 0.45)
        
        status = 'Settled'
        if movie_sales < 10000:
             status = 'Pending'
        elif movie_sales < 50000:
             status = 'Processing'
             
        settlement_report.append({
            'movie': m,
            'total_sales': int(movie_sales),
            'distributor_share': dist_share,
            'theater_share': theater_share,
            'status': status
        })
    
    # Live Shows (Shows in the future)
    live_shows = Show.objects.filter(show_time__gte=timezone.now()).count()

    # 2. Data Lists
    customers = User.objects.filter(role='CUSTOMER').order_by('-date_joined')[:50]
    movies = Movie.objects.all()
    upcoming = ComingSoon.objects.all()
    theaters = Theater.objects.all()

    context = {
        # Stats
        'total_users': total_users,
        'total_movies': total_movies,
        'total_theaters': total_theaters,
        'total_revenue': total_revenue,
        'tickets_sold': tickets_sold,
        'net_profit': net_profit,
        'net_profit': net_profit,
        'live_shows': live_shows,
        
        # Finance
        'share_theater': share_theater,
        'share_distributor': share_distributor,
        'share_tax': share_tax,
        'share_platform': share_platform,
        'settlement_report': settlement_report,
        
        # Lists
        'customers': customers,
        'movies': movies,
        'upcoming': upcoming,
        'theaters': theaters,
        
        # Forms
        'movie_form': MovieForm(),
        'upcoming_form': ComingSoonForm(),
        'theater_form': TheaterForm(),
        'booking_form': AdminBookingForm(),
    }
    return render(request, 'admin_dashboard.html', context)

def now_showing_view(request):
    movies = Movie.objects.all() # Fetch from DB
    return render(request, 'now_showing.html', {'movies': movies})

def upcoming_view(request):
    # For now, we can filter or just return all if no 'upcoming' flag exists yet
    # Assuming all movies for now or add a filter later
    coming_soon = ComingSoon.objects.all() 
    return render(request, 'upcoming.html', {'coming_soon': coming_soon})

def theater_dashboard_view(request):
    if not request.user.is_authenticated: # or check role
         return redirect('login')
         
    # Fetch data specific to the logged-in theater owner
    my_theaters = Theater.objects.filter(owner=request.user)
    my_screens = Screen.objects.filter(theater__in=my_theaters)
    my_movie_ids = Show.objects.filter(screen__in=my_screens).values_list('movie_id', flat=True).distinct()
    my_movies = Movie.objects.filter(id__in=my_movie_ids)
    all_movies = Movie.objects.all() # For adding new shows
    
    # Shows
    my_shows = Show.objects.filter(screen__in=my_screens).order_by('show_time')

    # Stats
    today = timezone.now().date()
    # Bookings for my shows
    bookings = Booking.objects.filter(show__screen__in=my_screens)
    today_bookings = bookings.filter(booked_at__date=today)
    
    tickets_sold_today = today_bookings.count()
    revenue_today = today_bookings.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    total_revenue = bookings.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    # Occupancy (Simplified: Total Seats Sold / Total Seats Capacity for Today's Shows)
    # This is complex to calculate exactly without aggregations on Shows vs Bookings
    # Estimation: 78% hardcoded or based on recent shows
    occupancy_rate = 78 

    # Recent Transactions
    recent_bookings = bookings.order_by('-booked_at')[:5]

    context = {
        'my_theaters': my_theaters,
        'my_screens': my_screens,
        'my_movies': all_movies, # Display all movies management
        'my_shows': my_shows,
        'tickets_sold_today': tickets_sold_today,
        'revenue_today': revenue_today,
        'total_revenue': total_revenue, # Added global revenue
        'recent_bookings': recent_bookings, # Added transactions
        'concession_sales': 3200, # Mock
        'occupancy_rate': occupancy_rate,
        'all_movies': all_movies,
        
        # Forms
        'movie_form': MovieForm(),
        'show_form': ShowForm(),
        'screen_form': ScreenForm(),
    }
    return render(request, 'theater_dashboard.html', context)

def add_movie(request):
    if request.method == 'POST':
        form = MovieForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('theater_dashboard')
    return redirect('theater_dashboard')

def delete_movie(request, movie_id):
    # Only admin should delete? Or theater owner can remove from THEIR list?
    # User requirement: "admin can remove movie".
    # Assuming theater owner just adds.
    if request.user.is_staff: # Admin check
        movie = Movie.objects.get(id=movie_id)
        movie.delete()
    return redirect('theater_dashboard')

def add_show(request):
    if request.method == 'POST':
        form = ShowForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('theater_dashboard')
    return redirect('theater_dashboard')

def delete_show(request, show_id):
    show = Show.objects.get(id=show_id)
    # Check ownership or admin
    if request.user.is_staff or show.screen.theater.owner == request.user:
        show.delete()
    return redirect('theater_dashboard')

def add_screen(request):
    if request.method == 'POST':
        form = ScreenForm(request.POST)
        if form.is_valid():
            # Ensure the theater belongs to the user
            theater = form.cleaned_data['theater']
            if theater.owner == request.user:
                form.save()
            else:
                pass # Error handling
            return redirect('theater_dashboard')
    return redirect('theater_dashboard')

def delete_screen(request, screen_id):
    screen = Screen.objects.get(id=screen_id)
    if request.user.is_staff or screen.theater.owner == request.user:
        screen.delete()
    return redirect('theater_dashboard')

def theaters_list(request):
    theaters = Theater.objects.filter(is_approved=True)
    return render(request, 'theaters.html', {'theaters': theaters})

def my_bookings_view(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-booked_at')
    return render(request, 'my_bookings.html', {'bookings': bookings})

def cancel_booking(request, booking_id):
    booking = Booking.objects.get(id=booking_id, user=request.user)
    
    # Calculate difference
    # Assuming Show Time logic... if simplistic:
    if booking.show.show_time > timezone.now() + datetime.timedelta(hours=4):
        booking.status = 'CANCELLED'
        booking.save()
    
    return redirect('my_bookings')

def payment_view(request):
    movie_id = request.GET.get('movie_id')
    movie_title = request.GET.get('movie', 'Unknown Movie')
    time = request.GET.get('time', '00:00')
    seats = request.GET.get('seats', '')
    price = request.GET.get('price', '0')
    img_url = request.GET.get('img', '')
    
    # Calculate tax breakdown (approx match UI)
    try:
        base_price = float(price)
    except:
        base_price = 0.0

    convenience_fee = 30.0
    gst = 28.0 
    total_amount = base_price + convenience_fee + gst
    
    context = {
        'movie_id': movie_id,
        'movie_title': movie_title,
        'time': time, # This is still loose, ideally we pass show_id
        'seats': seats,
        'base_price': base_price,
        'convenience_fee': convenience_fee,
        'gst': gst,
        'total_amount': total_amount,
        'seat_count': len(seats.split(',')) if seats else 0,
        'img_url': img_url
    }
    return render(request, 'payment.html', context)

from django.utils import timezone
import datetime
from .models import Screen, Seat, Show

def process_payment(request):
    if request.method == 'POST':
        movie_id = request.POST.get('movie_id') # Use ID if available
        movie_title = request.POST.get('movie_title')
        time_str = request.POST.get('time') 
        seats_str = request.POST.get('seats') 
        total_amount = request.POST.get('total_amount')
        
        # 1. Get Movie (Prefer ID)
        movie = None
        if movie_id:
            try:
                movie = Movie.objects.get(id=movie_id)
            except Movie.DoesNotExist:
                pass
        
        if not movie:
             # Fallback to title lookup (safer than creating new)
            movie = Movie.objects.filter(title__iexact=movie_title).first()
            
        if not movie:
             # Last resort: Create (but this is bad practice, keeping for robustness if absolutely needed)
             # Better to redirect with error
             pass # For now, let's assume it exists or fallback is okay-ish for dev.

        # 2. Get Theater (Fixed Logic)
        # Use first approved theater or specific one if passed
        theater = Theater.objects.filter(is_approved=True).first()
        if not theater:
             # Create default only if NO theaters exist
             owner = User.objects.filter(is_superuser=True).first() or request.user
             theater, _ = Theater.objects.get_or_create(name='Default Cinema', defaults={'city': 'City', 'owner': owner})

        screen = Screen.objects.filter(theater=theater).first()
        if not screen:
             screen, _ = Screen.objects.get_or_create(theater=theater, name='Screen 1', defaults={'total_seats': 100})
        
        # 3. Get or Create Show
        # In a real app, we should pass show_id. 
        # For now, we mock-find or create based on time string to keep flow working without deep refactor
        try:
             time_obj = datetime.datetime.strptime(time_str, '%I:%M %p').time()
        except:
             time_obj = timezone.now().time()
             
        # Use today's date + time
        booking_datetime = datetime.datetime.combine(timezone.now().date(), time_obj)
        booking_datetime = timezone.make_aware(booking_datetime)

        show, _ = Show.objects.get_or_create(
            movie=movie,
            screen=screen,
            show_time=booking_datetime, # This is fragile but "works" for the demo flow
            defaults={'price': 150.00}
        )
        
        # 4. Create Booking
        booking = Booking.objects.create(
            user=request.user,
            show=show,
            total_amount=total_amount,
            status='BOOKED',
            date=booking_datetime.date(),
            time=booking_datetime.time()
        )
        
        # 5. Link Seats
        if seats_str:
            seat_labels = [s.strip() for s in seats_str.split(',')]
            for label in seat_labels:
                if not label: continue
                # Parse A1, B2 etc.
                row = label[0]
                try:
                    number = int(label[1:])
                except:
                   number = 1
                    
                seat, _ = Seat.objects.get_or_create(
                    screen=screen,
                    row=row,
                    number=number,
                    defaults={'seat_type': 'Standard'}
                )
                booking.seats.add(seat)
            
        return redirect('my_bookings')
        
    return redirect('home')

# --- Admin CRUD Views ---

def admin_add_movie(request):
    if request.method == 'POST':
        form = MovieForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
    return redirect('admin_dashboard')

def admin_delete_movie(request, movie_id):
    if request.user.is_staff:
        Movie.objects.filter(id=movie_id).delete()
    return redirect('admin_dashboard')

def admin_add_upcoming(request):
    if request.method == 'POST':
        form = ComingSoonForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
    return redirect('admin_dashboard')

def admin_delete_upcoming(request, upcoming_id):
    if request.user.is_staff:
        ComingSoon.objects.filter(id=upcoming_id).delete()
    return redirect('admin_dashboard')

def admin_add_theater(request):
    if request.method == 'POST':
        form = TheaterForm(request.POST)
        if form.is_valid():
            theater = form.save(commit=False)
            theater.owner = request.user
            theater.is_approved = True # Auto-approve if admin adds it
            theater.save()
    return redirect('admin_dashboard')

def admin_delete_theater(request, theater_id):
    if request.user.is_staff:
        Theater.objects.filter(id=theater_id).delete()
    return redirect('admin_dashboard')

def admin_create_booking(request):
    if request.method == 'POST' and request.user.is_staff:
        form = AdminBookingForm(request.POST)
        if form.is_valid():
            show = form.cleaned_data['show']
            seats_str = form.cleaned_data['seats']
            customer_email = form.cleaned_data['customer_email']
            
            # Determine User
            booking_user = request.user
            if customer_email:
                try:
                    booking_user = User.objects.get(email=customer_email)
                except User.DoesNotExist:
                    pass # Fallback to admin or create error message (simplified: use admin)
            
            # Create Booking
            booking = Booking.objects.create(
                user=booking_user,
                show=show,
                movie=show.movie,
                total_amount=show.price * len(seats_str.split(',')), # Approx
                status='BOOKED',
                date=show.show_time.date(),
                time=show.show_time.time()
            )
            
            # Process Seats
            seat_labels = [s.strip() for s in seats_str.split(',')]
            for label in seat_labels:
                if not label: continue
                row = label[0].upper()
                try:
                    number = int(label[1:])
                except:
                    number = 1
                    
                seat, _ = Seat.objects.get_or_create(
                    screen=show.screen,
                    row=row,
                    number=number,
                    defaults={'seat_type': 'Standard'}
                )
                booking.seats.add(seat)
                
    return redirect('admin_dashboard')

def admin_download_report(request):
    if not request.user.is_staff:
        return redirect('home')

    # Prepare Data
    all_bookings = Booking.objects.all()
    active_movie_ids = all_bookings.values_list('movie_id', flat=True).distinct()
    active_movies = Movie.objects.filter(id__in=active_movie_ids)
    
    report_data = []
    
    total_revenue = 0.0
    total_dist_share = 0.0
    total_platform_share = 0.0
    
    for m in active_movies:
        movie_sales = all_bookings.filter(movie=m).aggregate(Sum('total_amount'))['total_amount__sum'] or 0
        movie_sales = float(movie_sales)
        
        dist_share = movie_sales * 0.40
        theater_share = movie_sales * 0.45
        platform_share = movie_sales * 0.15 # Remaining 15%
        
        status = 'Settled'
        if movie_sales < 10000:
             status = 'Pending'
        elif movie_sales < 50000:
             status = 'Processing'
        
        # Accumulate Totals
        total_revenue += movie_sales
        total_dist_share += dist_share
        total_platform_share += platform_share
             
        report_data.append({
            'movie': m.title,
            'sales': f"{movie_sales:,.2f}",
            'dist_share': f"{dist_share:,.2f}",
            'theater_share': f"{theater_share:,.2f}",
            'platform_share': f"{platform_share:,.2f}",
            'status': status
        })
        
    net_settlement = total_dist_share + total_platform_share # Just an example calculation

    context = {
        'report_data': report_data,
        'total_revenue': f"{total_revenue:,.2f}",
        'total_dist_share': f"{total_dist_share:,.2f}",
        'total_platform_share': f"{total_platform_share:,.2f}",
        'net_settlement': f"{net_settlement:,.2f}"
    }

    return render(request, 'admin_report.html', context)
