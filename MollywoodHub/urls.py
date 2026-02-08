"""
URL configuration for MollywoodHub project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from core import views


urlpatterns = [

    path('', views.home, name='home'),
    path('movie/<int:movie_id>/', views.movie_detail, name='movie_detail'),
    path('book/<int:show_id>/', views.seat_selection, name='seat_selection'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('user/', views.user_view, name='user'),
    path('dashboard/', views.admin_dashboard_view, name='admin_dashboard'),
    path('now-showing/', views.now_showing_view, name='now_showing'),
    path('upcoming/', views.upcoming_view, name='upcoming'),
    path('theater/', views.theater_dashboard_view, name='theater_dashboard'),
    path('theaters/', views.theaters_list, name='theaters_list'),
    path('my-bookings/', views.my_bookings_view, name='my_bookings'),
    path('payment/', views.payment_view, name='payment'),
    path('process-payment/', views.process_payment, name='process_payment'),
    path('cancel-booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
    path('theater/movie/add/', views.add_movie, name='add_movie'),
    path('theater/movie/delete/<int:movie_id>/', views.delete_movie, name='delete_movie'),
    path('theater/show/add/', views.add_show, name='add_show'),
    path('theater/show/delete/<int:show_id>/', views.delete_show, name='delete_show'),
    path('theater/screen/add/', views.add_screen, name='add_screen'),
    path('theater/screen/delete/<int:screen_id>/', views.delete_screen, name='delete_screen'),
    path('admin/movie/add/', views.admin_add_movie, name='admin_add_movie'),
    path('admin/movie/delete/<int:movie_id>/', views.admin_delete_movie, name='admin_delete_movie'),
    path('admin/upcoming/add/', views.admin_add_upcoming, name='admin_add_upcoming'),
    path('admin/upcoming/delete/<int:upcoming_id>/', views.admin_delete_upcoming, name='admin_delete_upcoming'),
    path('admin/theater/add/', views.admin_add_theater, name='admin_add_theater'),
    path('admin/theater/delete/<int:theater_id>/', views.admin_delete_theater, name='admin_delete_theater'),
    path('admin/booking/create/', views.admin_create_booking, name='admin_create_booking'),
    path('admin/report/download/', views.admin_download_report, name='admin_download_report'),
    path('admin/', admin.site.urls),
]

from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
