from django.contrib.auth.models import User
from apps.dashboard.models import Announcement, Event
from apps.materials.models import StudyMaterial
from django.utils import timezone
import os

# Create admin user if not exists
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@university.edu', 'admin123')
    print("Admin user created: admin / admin123")

# Create student user if not exists
if not User.objects.filter(username='student').exists():
    User.objects.create_user('student', 'student@university.edu', 'student123')
    print("Student user created: student / student123")

# Create sample announcements
admin_user = User.objects.get(username='admin')

if not Announcement.objects.exists():
    Announcement.objects.create(
        title="Welcome to Student Resource Platform",
        content="Welcome to our new Student Resource Platform! Here you can access study materials, view announcements, and stay updated with upcoming events. Please explore the platform and let us know if you have any feedback.",
        created_by=admin_user
    )
    
    Announcement.objects.create(
        title="Mid-term Examinations Schedule",
        content="Mid-term examinations will commence from October 15th, 2025. Please check your course schedules and prepare accordingly. All study materials are available in the Materials section.",
        created_by=admin_user
    )
    
    print("Sample announcements created")

# Create sample events
if not Event.objects.exists():
    Event.objects.create(
        title="Mid-term Exams Begin",
        description="Mid-term examinations for all courses will begin. Please ensure you have reviewed all study materials and are prepared.",
        event_date=timezone.datetime(2025, 10, 15, 9, 0, tzinfo=timezone.get_current_timezone()),
        created_by=admin_user
    )
    
    Event.objects.create(
        title="Project Submission Deadline",
        description="Final deadline for semester project submissions. Please submit your projects through the platform.",
        event_date=timezone.datetime(2025, 10, 30, 23, 59, tzinfo=timezone.get_current_timezone()),
        created_by=admin_user
    )
    
    print("Sample events created")

print("Setup complete!")
print("\nLogin Credentials:")
print("==================")
print("Admin User:")
print("  Username: admin")
print("  Password: admin123")
print("  Email: admin@university.edu")
print("")
print("Student User:")
print("  Username: student")
print("  Password: student123")
print("  Email: student@university.edu")
print("")
print("Access the platform at: http://127.0.0.1:8000/")
print("Admin panel at: http://127.0.0.1:8000/admin/")