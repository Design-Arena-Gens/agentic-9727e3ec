"""
URL configuration for netball_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from players import views as player_views

urlpatterns = [
    # Django Admin
    path('admin/', admin.site.urls),

    # Public Pages
    path('', player_views.home, name='home'),
    path('register/', player_views.register_player, name='register_player'),
    path('search/', player_views.search_player, name='search_player'),

    # Admin Pages
    path('admin-login/', player_views.admin_login_view, name='admin_login'),
    path('admin-logout/', player_views.admin_logout_view, name='admin_logout'),
    path('admin-dashboard/', player_views.admin_dashboard, name='admin_dashboard'),
    path('admin/tournaments/', player_views.manage_tournaments, name='manage_tournaments'),
    path('admin/teams/', player_views.manage_teams, name='manage_teams'),
    path('admin/assign-player/<int:player_id>/', player_views.assign_player_to_team, name='assign_player_to_team'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
