from django.contrib.auth.models import User
from apps.materials.models import StudyMaterial
from django.core.files import File
import os

# Get admin user
admin_user = User.objects.get(username='admin')

# Create downloadable resources
resources_data = [
    {
        'title': 'Student Study Guide - Effective Learning Techniques',
        'description': 'A comprehensive guide covering time management, note-taking methods, study techniques, exam preparation, research skills, and academic writing tips. Essential resource for university students looking to improve their academic performance.',
        'course': 'General',
        'type': 'study_guide',
        'file_path': 'media/uploads/General/Student_Study_Guide.txt',
        'is_featured': True,
    },
    {
        'title': 'Programming Fundamentals Reference Guide',
        'description': 'Complete reference guide for beginner programmers covering programming concepts, data types, control structures, functions, OOP, algorithms, best practices, and debugging techniques. Includes examples in multiple programming languages.',
        'course': 'Computer Science',
        'type': 'reference',
        'file_path': 'media/uploads/General/Programming_Fundamentals_Reference.txt',
        'is_featured': True,
    }
]

print("Adding downloadable resources...")

for resource_data in resources_data:
    # Check if resource already exists
    if not StudyMaterial.objects.filter(title=resource_data['title']).exists():
        
        # Create the study material object
        study_material = StudyMaterial(
            title=resource_data['title'],
            description=resource_data['description'],
            course=resource_data['course'],
            type=resource_data['type'],
            uploaded_by=admin_user,
            is_featured=resource_data['is_featured'],
        )
        
        # Open and attach the file
        file_path = resource_data['file_path']
        if os.path.exists(file_path):
            with open(file_path, 'rb') as f:
                file_name = os.path.basename(file_path)
                study_material.file.save(
                    file_name,
                    File(f),
                    save=True
                )
            print(f"✅ Created: {resource_data['title']}")
        else:
            print(f"❌ File not found: {file_path}")
    else:
        print(f"⚠️  Already exists: {resource_data['title']}")

print("\n📊 Summary:")
print(f"Total materials in database: {StudyMaterial.objects.count()}")
print(f"Featured materials: {StudyMaterial.objects.filter(is_featured=True).count()}")

# Display all materials
print("\n📚 All Study Materials:")
for material in StudyMaterial.objects.all():
    status = "⭐ Featured" if material.is_featured else "📄 Regular"
    print(f"  {status} - {material.title} ({material.course})")

print("\n🎉 Download resources have been added successfully!")
print("Students can now access these materials from the Materials section.")