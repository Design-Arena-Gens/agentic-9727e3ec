from django.contrib import admin
from .models import Player, PlayerTournamentRegistration

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ['player_number', 'name', 'date_of_birth', 'gender', 'playing_position', 'institution_name', 'team', 'get_age_display']
    list_filter = ['gender', 'playing_position', 'team__tournament', 'team']
    search_fields = ['player_number', 'name', 'institution_name']
    readonly_fields = ['player_number', 'created_at', 'updated_at']

    def get_age_display(self, obj):
        return f"{obj.calculate_age()} yrs ({obj.get_age_category()})"
    get_age_display.short_description = 'Age'

@admin.register(PlayerTournamentRegistration)
class PlayerTournamentRegistrationAdmin(admin.ModelAdmin):
    list_display = ['player', 'tournament', 'consent_given', 'registered_at']
    list_filter = ['tournament', 'consent_given']
    search_fields = ['player__name', 'player__player_number', 'tournament__name']
