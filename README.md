# Netball Player Registration System

A comprehensive Django-based web application for managing netball player registrations, tournaments, and team assignments.

## Features

### Player Features
- **Player Registration**: Register with name, DOB, gender, position, photo, and institution
- **Unique Player Number**: Automatically generated 4-digit player number
- **Tournament Selection**: Choose tournaments to participate in during registration
- **Player Search**: Search player details using player number

### Admin Features
- **Admin Dashboard**: Comprehensive dashboard with statistics and filters
- **Tournament Management**: Create and manage tournaments
- **Team Management**: Create teams with name, logo, and mentor
- **Player Assignment**: Assign players to teams
- **Advanced Filtering**: Filter by:
  - Age categories (Under 14, 16, 17, 19, Women, Men)
  - Gender (Male/Female)
  - Tournament
  - Team
  - Search by name/number/institution

## Technology Stack
- **Backend**: Django 5.2
- **Frontend**: Bootstrap 5, HTMX, JavaScript
- **Database**: SQLite (development)
- **File Storage**: Local media storage

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run migrations:
```bash
python manage.py migrate
```

3. Create superuser (admin):
```bash
python manage.py createsuperuser
```

4. Run development server:
```bash
python manage.py runserver
```

5. Access the application:
- Public site: http://localhost:8000/
- Admin dashboard: http://localhost:8000/admin-login/
- Django admin: http://localhost:8000/admin/

## Default Admin Credentials
- Username: `admin`
- Password: `admin123`

## Usage

### For Players
1. Visit the home page
2. Fill in registration form
3. Select tournaments to participate
4. Note down your 4-digit player number
5. Search your details anytime using player number

### For Admins
1. Login at /admin-login/
2. Create tournaments in Django admin or via manage tournaments page
3. Create teams for tournaments
4. View all players in dashboard
5. Use filters to find specific players
6. Assign players to teams using HTMX interface

## Project Structure
```
netball_system/
├── players/          # Player app
├── tournaments/      # Tournament and team app
├── templates/        # HTML templates
├── static/          # CSS, JS files
├── media/           # Uploaded files
└── manage.py
```

## Key Models
- **Player**: Stores player information and generates unique number
- **Tournament**: Tournament details
- **Team**: Team with logo and mentor
- **PlayerTournamentRegistration**: Links players to tournaments with consent

## License
MIT License