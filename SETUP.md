# Setup Instructions for Student Resource Platform

## Before You Begin

You'll need to install the following software on your Windows system:

### 1. Install Python 3.8+
- Download from: https://www.python.org/downloads/
- During installation, make sure to check "Add Python to PATH"
- Verify installation: Open PowerShell and run `python --version`

### 2. Install Git
- Download from: https://git-scm.com/download/win
- Use default installation options
- Verify installation: Open PowerShell and run `git --version`

## Project Setup Steps

Once Python and Git are installed:

### 1. Clone the Repository
```bash
git clone https://github.com/RahasoftBwire/abass.git
cd abass
```

### 2. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Admin User
```bash
python manage.py createsuperuser
```

### 6. Run the Server
```bash
python manage.py runserver
```

### 7. Access the Application
- Open browser and go to: http://localhost:8000
- Admin panel: http://localhost:8000/admin

## Project Features

- **Professional Design**: Modern gradient backgrounds, animations, and responsive layout
- **Complete Authentication**: Login, registration, and role-based access
- **Study Materials**: Upload, categorize, search, and download academic resources
- **Admin Panel**: Comprehensive management interface
- **Announcements**: Create and manage important notifications
- **Events**: Schedule and track academic events
- **Dashboard**: Personalized overview for students and administrators

## File Structure

The project follows Django best practices with:
- Modular app structure
- Professional templates with base template inheritance
- Static files organization
- Media file handling
- Comprehensive styling with CSS3 and animations

## Next Steps

1. Install Python and Git
2. Follow setup steps above
3. Customize the platform for your institution
4. Deploy to production server when ready

## Troubleshooting

- If Python is not recognized, ensure it's added to your system PATH
- If you get permission errors, try running PowerShell as Administrator
- For any package installation issues, try upgrading pip: `python -m pip install --upgrade pip`