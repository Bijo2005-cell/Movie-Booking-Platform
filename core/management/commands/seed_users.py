from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    help = 'Seeds the database with specific users'

    def handle(self, *args, **options):
        User = get_user_model()
        users_data = [
            {'username': 'besil', 'email': 'besil@gmail.com', 'password': 'besil@123', 'is_superuser': True, 'role': 'ADMIN'},
            {'username': 'bijo', 'email': 'bijo@gmail.com', 'password': 'bijo@123', 'is_superuser': False, 'role': 'THEATER_OWNER'},
            {'username': 'tom', 'email': 'tom@gmail.com', 'password': 'tom@123', 'is_superuser': False, 'role': 'CUSTOMER'},
        ]

        # Users
        for user_data in users_data:
            user, created = User.objects.get_or_create(username=user_data['username'], email=user_data['email'])
            user.set_password(user_data['password'])
            user.is_superuser = user_data['is_superuser']
            user.is_staff = user_data['is_superuser']
            user.role = user_data['role']
            user.save()
            action = "Created" if created else "Updated"
            self.stdout.write(self.style.SUCCESS(f'{action} user: {user.username} ({user.role})'))

        # Movies
        from core.models import Movie, Theater, Screen
        import datetime
        
        if Movie.objects.count() == 0:
            movies = [
                {'title': 'Dune: Part Two', 'genre': 'Sci-Fi / English', 'img': 'https://image.tmdb.org/t/p/w500/1pdfLvkbY9ohJlCjQH2CZjjYVvJ.jpg'}, 
                {'title': 'Manjummel Boys', 'genre': 'Survival / Malayalam', 'img': 'https://www.acmodasi.in/amdb/images/movie/i/o/manjummel-boys-2024-9GKQjl.jpg'},
                {'title': 'Leo', 'genre': 'Action / Tamil', 'img': 'https://th.bing.com/th/id/OIP.C71mhnP1PZA9NomdvtWGhwHaLP?w=202&h=308&c=7&r=0&o=7&dpr=1.1&pid=1.7&rm=3'},
                {'title': 'Jawan', 'genre': 'Action / Hindi', 'img': 'https://wallpapercave.com/wp/wp12803837.jpg'},
            ]
            for m in movies:
                Movie.objects.create(
                    title=m['title'], 
                    genre=m['genre'], 
                    # Store URL directly in ImageField (treated as string)
                    poster_image=m['img'],
                    release_date=datetime.date.today(), 
                    duration_minutes=120
                )
            self.stdout.write(self.style.SUCCESS('Seeded Movies'))

        # Theaters (Owned by bijo)
        bijo = User.objects.get(username='bijo')
        if Theater.objects.filter(owner=bijo).count() == 0:
            t1 = Theater.objects.create(owner=bijo, name='Cinemax Downtown', city='Kochi', address='City Center Mall', is_approved=True)
            Screen.objects.create(theater=t1, name='IMAX Screen', total_seats=200)
            
            t2 = Theater.objects.create(owner=bijo, name='PVR Gold', city='Kochi', address='Oberon Mall', is_approved=True) 
            Screen.objects.create(theater=t2, name='Gold Class', total_seats=50)
            
            self.stdout.write(self.style.SUCCESS('Seeded Theaters for Bijo'))
