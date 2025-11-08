from django.db import models
from tournaments.models import Tournament, Team
import random

def generate_player_number():
    """Generate a unique 4-digit player number"""
    while True:
        number = random.randint(1000, 9999)
        if not Player.objects.filter(player_number=number).exists():
            return number

class Player(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]

    POSITION_CHOICES = [
        ('GS', 'Goal Shooter'),
        ('GA', 'Goal Attack'),
        ('WA', 'Wing Attack'),
        ('C', 'Centre'),
        ('WD', 'Wing Defence'),
        ('GD', 'Goal Defence'),
        ('GK', 'Goal Keeper'),
    ]

    # Basic Information
    player_number = models.CharField(max_length=4, unique=True, editable=False)
    name = models.CharField(max_length=200)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    playing_position = models.CharField(max_length=2, choices=POSITION_CHOICES)
    photo = models.ImageField(upload_to='player_photos/', default='default_player.png', blank=True)
    institution_name = models.CharField(max_length=300, help_text="School/College/Village Name")

    # Tournament Registration
    tournaments = models.ManyToManyField(Tournament, through='PlayerTournamentRegistration', related_name='registered_players')

    # Team Assignment
    team = models.ForeignKey(Team, on_delete=models.SET_NULL, null=True, blank=True, related_name='players')

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.player_number:
            self.player_number = str(generate_player_number())
        super().save(*args, **kwargs)

    def calculate_age(self):
        """Calculate player's age"""
        from datetime import date
        today = date.today()
        age = today.year - self.date_of_birth.year - ((today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))
        return age

    def get_age_category(self):
        """Get age category for filtering"""
        age = self.calculate_age()
        if age < 14:
            return 'Under 14'
        elif age < 16:
            return 'Under 16'
        elif age < 17:
            return 'Under 17'
        elif age < 19:
            return 'Under 19'
        else:
            if self.gender == 'F':
                return 'Women'
            else:
                return 'Men'

    def __str__(self):
        return f"{self.name} ({self.player_number})"

    class Meta:
        ordering = ['-created_at']


class PlayerTournamentRegistration(models.Model):
    player = models.ForeignKey(Player, on_delete=models.CASCADE)
    tournament = models.ForeignKey(Tournament, on_delete=models.CASCADE)
    consent_given = models.BooleanField(default=False)
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['player', 'tournament']
        ordering = ['-registered_at']

    def __str__(self):
        return f"{self.player.name} - {self.tournament.name}"
