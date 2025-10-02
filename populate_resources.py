from django.contrib.auth.models import User
from apps.resources.models import Faculty, ExternalResource

# Get admin user
admin_user = User.objects.get(username='admin')

# Create Faculties
faculties_data = [
    {
        'name': 'Information Technology',
        'description': 'Computer Science, Software Engineering, Web Development, Programming',
        'icon': 'fas fa-laptop-code'
    },
    {
        'name': 'Engineering',
        'description': 'Mechanical, Electrical, Civil, Chemical Engineering',
        'icon': 'fas fa-cogs'
    },
    {
        'name': 'Business Administration',
        'description': 'Management, Marketing, Finance, Entrepreneurship',
        'icon': 'fas fa-briefcase'
    },
    {
        'name': 'Natural Sciences',
        'description': 'Biology, Chemistry, Physics, Mathematics',
        'icon': 'fas fa-microscope'
    },
    {
        'name': 'Medicine & Health',
        'description': 'Medical Studies, Nursing, Public Health, Pharmacy',
        'icon': 'fas fa-user-md'
    },
    {
        'name': 'Arts & Humanities',
        'description': 'Literature, History, Philosophy, Languages',
        'icon': 'fas fa-palette'
    },
    {
        'name': 'Social Sciences',
        'description': 'Psychology, Sociology, Political Science, Economics',
        'icon': 'fas fa-users'
    },
]

print("Creating faculties...")
for faculty_data in faculties_data:
    faculty, created = Faculty.objects.get_or_create(
        name=faculty_data['name'],
        defaults={
            'description': faculty_data['description'],
            'icon': faculty_data['icon']
        }
    )
    if created:
        print(f"Created faculty: {faculty.name}")

# Get created faculties
it_faculty = Faculty.objects.get(name='Information Technology')
engineering_faculty = Faculty.objects.get(name='Engineering')
business_faculty = Faculty.objects.get(name='Business Administration')
science_faculty = Faculty.objects.get(name='Natural Sciences')
medicine_faculty = Faculty.objects.get(name='Medicine & Health')
arts_faculty = Faculty.objects.get(name='Arts & Humanities')
social_faculty = Faculty.objects.get(name='Social Sciences')

# Create IT Resources
it_resources = [
    {
        'title': 'W3Schools',
        'description': 'Free web development tutorials covering HTML, CSS, JavaScript, Python, SQL, and more. Perfect for beginners and intermediate learners.',
        'url': 'https://www.w3schools.com/',
        'resource_type': 'tutorial',
        'rating': 5,
        'is_featured': True,
    },
    {
        'title': 'MDN Web Docs',
        'description': 'Comprehensive documentation for web technologies including HTML, CSS, and JavaScript. Created and maintained by Mozilla.',
        'url': 'https://developer.mozilla.org/',
        'resource_type': 'documentation',
        'rating': 5,
        'is_featured': True,
    },
    {
        'title': 'freeCodeCamp',
        'description': 'Learn to code for free with interactive coding challenges and projects. Full-stack web development certification.',
        'url': 'https://www.freecodecamp.org/',
        'resource_type': 'course',
        'rating': 5,
        'is_featured': True,
    },
    {
        'title': 'GitHub',
        'description': 'Version control platform for collaborative coding. Essential tool for software development and open source projects.',
        'url': 'https://github.com/',
        'resource_type': 'tool',
        'rating': 5,
    },
    {
        'title': 'Stack Overflow',
        'description': 'Programming Q&A community where developers help each other solve coding problems.',
        'url': 'https://stackoverflow.com/',
        'resource_type': 'website',
        'rating': 5,
    },
    {
        'title': 'Codecademy',
        'description': 'Interactive coding courses in various programming languages and technologies.',
        'url': 'https://www.codecademy.com/',
        'resource_type': 'course',
        'rating': 4,
        'is_free': False,
    },
]

# Create Engineering Resources
engineering_resources = [
    {
        'title': 'Khan Academy Engineering',
        'description': 'Free engineering courses covering electrical engineering, mechanical systems, and more.',
        'url': 'https://www.khanacademy.org/science/electrical-engineering',
        'resource_type': 'course',
        'rating': 5,
        'is_featured': True,
    },
    {
        'title': 'AutoCAD Learning Center',
        'description': 'Official AutoCAD tutorials and learning resources for CAD design and drafting.',
        'url': 'https://www.autodesk.com/learning',
        'resource_type': 'tutorial',
        'rating': 4,
    },
    {
        'title': 'Engineering Toolbox',
        'description': 'Comprehensive engineering reference with formulas, calculations, and technical data.',
        'url': 'https://www.engineeringtoolbox.com/',
        'resource_type': 'reference',
        'rating': 4,
    },
    {
        'title': 'MIT OpenCourseWare Engineering',
        'description': 'Free engineering courses from MIT including mechanical, electrical, and civil engineering.',
        'url': 'https://ocw.mit.edu/courses/engineering/',
        'resource_type': 'course',
        'rating': 5,
    },
]

# Create Business Resources
business_resources = [
    {
        'title': 'Coursera Business Courses',
        'description': 'University-level business courses covering management, finance, marketing, and entrepreneurship.',
        'url': 'https://www.coursera.org/browse/business',
        'resource_type': 'course',
        'rating': 4,
        'is_featured': True,
    },
    {
        'title': 'Harvard Business Review',
        'description': 'Business insights, case studies, and management best practices from Harvard Business School.',
        'url': 'https://hbr.org/',
        'resource_type': 'website',
        'rating': 5,
        'is_free': False,
    },
    {
        'title': 'Small Business Administration (SBA)',
        'description': 'Resources for starting and managing a business, including funding, planning, and legal guidance.',
        'url': 'https://www.sba.gov/',
        'resource_type': 'website',
        'rating': 4,
    },
    {
        'title': 'Investopedia',
        'description': 'Financial education website with explanations of investment, finance, and business concepts.',
        'url': 'https://www.investopedia.com/',
        'resource_type': 'reference',
        'rating': 4,
    },
]

# Create Science Resources
science_resources = [
    {
        'title': 'Khan Academy Sciences',
        'description': 'Free science courses covering biology, chemistry, physics, and mathematics.',
        'url': 'https://www.khanacademy.org/science',
        'resource_type': 'course',
        'rating': 5,
        'is_featured': True,
    },
    {
        'title': 'PubMed',
        'description': 'Database of scientific literature and research papers in life sciences and biomedical topics.',
        'url': 'https://pubmed.ncbi.nlm.nih.gov/',
        'resource_type': 'reference',
        'rating': 5,
    },
    {
        'title': 'Wolfram Alpha',
        'description': 'Computational engine for mathematics, science, and engineering calculations.',
        'url': 'https://www.wolframalpha.com/',
        'resource_type': 'tool',
        'rating': 4,
    },
    {
        'title': 'Nature Education',
        'description': 'Free educational resources in science from Nature Publishing Group.',
        'url': 'https://www.nature.com/scitable/',
        'resource_type': 'website',
        'rating': 4,
    },
]

# Create Medicine Resources
medicine_resources = [
    {
        'title': 'MedlinePlus',
        'description': 'Reliable health information from the National Library of Medicine.',
        'url': 'https://medlineplus.gov/',
        'resource_type': 'reference',
        'rating': 5,
        'is_featured': True,
    },
    {
        'title': 'WebMD',
        'description': 'Medical information, symptom checker, and health tools.',
        'url': 'https://www.webmd.com/',
        'resource_type': 'website',
        'rating': 4,
    },
    {
        'title': 'Coursera Medical Courses',
        'description': 'University medical and health courses including anatomy, pharmacology, and public health.',
        'url': 'https://www.coursera.org/browse/health',
        'resource_type': 'course',
        'rating': 4,
    },
]

# Create Arts Resources
arts_resources = [
    {
        'title': 'Google Arts & Culture',
        'description': 'Virtual museum tours, art collections, and cultural heritage from around the world.',
        'url': 'https://artsandculture.google.com/',
        'resource_type': 'website',
        'rating': 5,
        'is_featured': True,
    },
    {
        'title': 'Project Gutenberg',
        'description': 'Free digital library with over 60,000 books including classic literature.',
        'url': 'https://www.gutenberg.org/',
        'resource_type': 'reference',
        'rating': 4,
    },
    {
        'title': 'Duolingo',
        'description': 'Free language learning platform with courses in over 40 languages.',
        'url': 'https://www.duolingo.com/',
        'resource_type': 'course',
        'rating': 4,
    },
]

# Create Social Sciences Resources
social_resources = [
    {
        'title': 'APA Style Guidelines',
        'description': 'Official style guide for psychology and social sciences research and writing.',
        'url': 'https://apastyle.apa.org/',
        'resource_type': 'reference',
        'rating': 5,
    },
    {
        'title': 'SAGE Research Methods',
        'description': 'Comprehensive guide to research methods in social sciences.',
        'url': 'https://methods.sagepub.com/',
        'resource_type': 'reference',
        'rating': 4,
        'is_free': False,
    },
    {
        'title': 'TED Talks Social Sciences',
        'description': 'Inspiring talks on psychology, sociology, economics, and human behavior.',
        'url': 'https://www.ted.com/topics/social+science',
        'resource_type': 'website',
        'rating': 4,
        'is_featured': True,
    },
]

# Create all resources
resources_data = [
    (it_faculty, it_resources),
    (engineering_faculty, engineering_resources),
    (business_faculty, business_resources),
    (science_faculty, science_resources),
    (medicine_faculty, medicine_resources),
    (arts_faculty, arts_resources),
    (social_faculty, social_resources),
]

print("Creating external resources...")
for faculty, resources in resources_data:
    for resource_data in resources:
        resource, created = ExternalResource.objects.get_or_create(
            title=resource_data['title'],
            faculty=faculty,
            defaults={
                'description': resource_data['description'],
                'url': resource_data['url'],
                'resource_type': resource_data['resource_type'],
                'rating': resource_data['rating'],
                'is_featured': resource_data.get('is_featured', False),
                'is_free': resource_data.get('is_free', True),
                'created_by': admin_user,
            }
        )
        if created:
            print(f"Created resource: {resource.title} for {faculty.name}")

print("\nExternal Resources Setup Complete!")
print(f"Created {Faculty.objects.count()} faculties")
print(f"Created {ExternalResource.objects.count()} external resources")
print(f"Featured resources: {ExternalResource.objects.filter(is_featured=True).count()}")