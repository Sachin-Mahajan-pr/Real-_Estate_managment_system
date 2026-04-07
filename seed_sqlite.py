import os
import django
import hashlib

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rems_django.settings')
django.setup()

from core.models import Admin, UserProfile, PropertyType, Country, State, City, Page

def md5_hash(text):
    return hashlib.md5(text.encode()).hexdigest()

def seed():
    print("Seeding database...")
    
    # Create Admin
    if not Admin.objects.filter(user_name='admin').exists():
        Admin.objects.create(
            admin_name='Admin User',
            user_name='admin',
            mobile_number=1234567890,
            email='admin@test.com',
            password=md5_hash('Test@123')
        )
        print("- Admin created (admin / Test@123)")

    # Create Broker
    if not UserProfile.objects.filter(email='test@gmail.com').exists():
        UserProfile.objects.create(
            full_name='Test Broker',
            email='test@gmail.com',
            mobile_number=9876543210,
            password=md5_hash('Test@123'),
            user_type=1 # Broker
        )
        print("- Broker created (test@gmail.com / Test@123)")

    # Create User
    if not UserProfile.objects.filter(email='testuser2@gmail.com').exists():
        UserProfile.objects.create(
            full_name='Test User',
            email='testuser2@gmail.com',
            mobile_number=8888888888,
            password=md5_hash('Test@123'),
            user_type=3 # User
        )
        print("- User created (testuser2@gmail.com / Test@123)")

    # Create master data
    prop_type, _ = PropertyType.objects.get_or_create(property_type='Apartment')
    PropertyType.objects.get_or_create(property_type='Villa')
    PropertyType.objects.get_or_create(property_type='Office')
    print("- Property types created")

    country, _ = Country.objects.get_or_create(country_name='USA')
    state, _ = State.objects.get_or_create(country=country, state_name='New York')
    City.objects.get_or_create(country=country, state=state, city_name='Manhattan')
    print("- Location master data created")

    # Create CMS pages
    Page.objects.get_or_create(page_type='aboutus', defaults={'page_title': 'About Us', 'page_description': 'This is the About Us page content migrated to SQLite.'})
    Page.objects.get_or_create(page_type='contactus', defaults={'page_title': 'Contact Us', 'page_description': 'This is the Contact Us page content.', 'email': 'contact@rems.com', 'mobile_number': 1234567890})
    print("- CMS pages created")

    print("\nSeeding complete! You can now run 'python manage.py runserver'")

if __name__ == '__main__':
    seed()
