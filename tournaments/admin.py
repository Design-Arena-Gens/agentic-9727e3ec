from django.contrib import admin
from .models import Tournament, Team

@admin.register(Tournament)
class TournamentAdmin(admin.ModelAdmin):
    list_display = ['name', 'start_date', 'end_date', 'is_active', 'created_at']
    list_filter = ['is_active', 'start_date']
    search_fields = ['name', 'description']
    date_hierarchy = 'start_date'

@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ['name', 'tournament', 'mentor', 'created_at']
    list_filter = ['tournament']
    search_fields = ['name', 'mentor']
