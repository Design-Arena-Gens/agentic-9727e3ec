from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db.models import Q, Count
from .models import Player, PlayerTournamentRegistration
from tournaments.models import Tournament, Team
from datetime import date

def home(request):
    """Home page with registration form"""
    tournaments = Tournament.objects.filter(is_active=True)
    return render(request, 'players/home.html', {'tournaments': tournaments})

def register_player(request):
    """Player registration"""
    if request.method == 'POST':
        try:
            # Create player
            player = Player.objects.create(
                name=request.POST['name'],
                date_of_birth=request.POST['date_of_birth'],
                gender=request.POST['gender'],
                playing_position=request.POST['playing_position'],
                institution_name=request.POST['institution_name'],
            )

            # Handle photo upload
            if 'photo' in request.FILES:
                player.photo = request.FILES['photo']
                player.save()

            # Register for selected tournaments
            tournament_ids = request.POST.getlist('tournaments')
            for tournament_id in tournament_ids:
                tournament = Tournament.objects.get(id=tournament_id)
                PlayerTournamentRegistration.objects.create(
                    player=player,
                    tournament=tournament,
                    consent_given=True
                )

            messages.success(request, f'Registration successful! Your player number is: {player.player_number}. Please note this number for future reference.')
            return render(request, 'players/registration_success.html', {'player': player})

        except Exception as e:
            messages.error(request, f'Registration failed: {str(e)}')
            return redirect('home')

    return redirect('home')

def search_player(request):
    """Search player by player number"""
    player = None
    if request.method == 'POST' or request.GET.get('player_number'):
        player_number = request.POST.get('player_number') or request.GET.get('player_number')
        try:
            player = Player.objects.get(player_number=player_number)
            registrations = PlayerTournamentRegistration.objects.filter(player=player).select_related('tournament')
            return render(request, 'players/search_result.html', {
                'player': player,
                'registrations': registrations
            })
        except Player.DoesNotExist:
            messages.error(request, 'Player not found with this number.')

    return render(request, 'players/search.html', {'player': player})

# Admin Views
def admin_login_view(request):
    """Admin login page"""
    if request.user.is_authenticated:
        return redirect('admin_dashboard')

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')
        else:
            messages.error(request, 'Invalid credentials or you are not authorized.')

    return render(request, 'admin/admin_login.html')

@login_required
def admin_logout_view(request):
    """Admin logout"""
    logout(request)
    messages.success(request, 'Logged out successfully.')
    return redirect('admin_login')

@login_required
def admin_dashboard(request):
    """Admin dashboard with filters"""
    if not request.user.is_staff:
        return redirect('home')

    # Get filter parameters
    age_filter = request.GET.get('age', '')
    gender_filter = request.GET.get('gender', '')
    tournament_filter = request.GET.get('tournament', '')
    team_filter = request.GET.get('team', '')
    search_query = request.GET.get('search', '')

    # Base queryset
    players = Player.objects.all().select_related('team', 'team__tournament')

    # Apply filters
    if age_filter:
        filtered_players = []
        for player in players:
            age_category = player.get_age_category()
            if age_filter == age_category:
                filtered_players.append(player.id)
        players = players.filter(id__in=filtered_players)

    if gender_filter:
        players = players.filter(gender=gender_filter)

    if tournament_filter:
        players = players.filter(
            Q(team__tournament_id=tournament_filter) |
            Q(tournaments__id=tournament_filter)
        ).distinct()

    if team_filter:
        players = players.filter(team_id=team_filter)

    if search_query:
        players = players.filter(
            Q(name__icontains=search_query) |
            Q(player_number__icontains=search_query) |
            Q(institution_name__icontains=search_query)
        )

    # Get all tournaments and teams for filter dropdowns
    tournaments = Tournament.objects.all()
    teams = Team.objects.all().select_related('tournament')

    # Statistics
    total_players = Player.objects.count()
    total_tournaments = Tournament.objects.count()
    total_teams = Team.objects.count()
    unassigned_players = Player.objects.filter(team__isnull=True).count()

    context = {
        'players': players,
        'tournaments': tournaments,
        'teams': teams,
        'age_filter': age_filter,
        'gender_filter': gender_filter,
        'tournament_filter': tournament_filter,
        'team_filter': team_filter,
        'search_query': search_query,
        'total_players': total_players,
        'total_tournaments': total_tournaments,
        'total_teams': total_teams,
        'unassigned_players': unassigned_players,
        'age_categories': ['Under 14', 'Under 16', 'Under 17', 'Under 19', 'Women', 'Men'],
    }

    return render(request, 'admin/dashboard.html', context)

@login_required
def assign_player_to_team(request, player_id):
    """Assign player to team via HTMX"""
    if not request.user.is_staff:
        return JsonResponse({'error': 'Unauthorized'}, status=403)

    if request.method == 'POST':
        player = get_object_or_404(Player, id=player_id)
        team_id = request.POST.get('team_id')

        if team_id:
            team = get_object_or_404(Team, id=team_id)
            player.team = team
            player.save()
            return JsonResponse({
                'success': True,
                'message': f'{player.name} assigned to {team.name}',
                'team_name': team.name
            })
        else:
            player.team = None
            player.save()
            return JsonResponse({
                'success': True,
                'message': f'{player.name} removed from team',
                'team_name': 'Not Assigned'
            })

    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required
def manage_tournaments(request):
    """Manage tournaments"""
    if not request.user.is_staff:
        return redirect('home')

    tournaments = Tournament.objects.all().annotate(
        player_count=Count('registered_players'),
        team_count=Count('teams')
    )

    return render(request, 'admin/manage_tournaments.html', {'tournaments': tournaments})

@login_required
def manage_teams(request):
    """Manage teams"""
    if not request.user.is_staff:
        return redirect('home')

    teams = Team.objects.all().select_related('tournament').annotate(
        player_count=Count('players')
    )

    tournaments = Tournament.objects.all()

    return render(request, 'admin/manage_teams.html', {
        'teams': teams,
        'tournaments': tournaments
    })
