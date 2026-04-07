import os
import django
import sys

# Add the current directory to sys.path
sys.path.append(os.getcwd())
import shutil

# Set up Django environment
os.environ['DJANGO_SETTINGS_MODULE'] = 'rems_django.settings'
print("Step 1: Setting up Django...")
django.setup()
print("Step 2: Django setup complete.")

from core.models import Property, UserProfile, Country, State, City

def seed_property():
    print("Seeding dummy property...")
    
    # Check if a broker exists to associate with the property
    broker = UserProfile.objects.filter(user_type=1).first()
    if not broker:
        print("Error: No broker found in database. Run seed_sqlite.py first.")
        return
    
    # Update broker image if not set
    if not broker.user_image:
        broker.user_image = 'broker_placeholder.jpg'
        broker.save()
        print("- Broker image set to 'broker_placeholder.jpg'")

    # Check if locations exist
    country = Country.objects.filter(country_name='India').first()
    if not country:
        print("Error: No India country found. Run seed_india.py first.")
        return
        
    state = State.objects.filter(country=country).first()
    city = City.objects.filter(state=state).first()

    # Define property details
    prop_data = {
        'property_title': 'Luxury Villa in ' + city.city_name,
        'property_id': 'PROP1001',
        'type': 'Villa',
        'status': 'Sale',
        'location': city.city_name,
        'bedrooms': 4,
        'bathrooms': 3,
        'floors': 2,
        'garages': '1',
        'area': '3500 sqft',
        'address': '123 Elite Street, ' + city.city_name,
        'city': city.city_name,
        'state': state.state_name,
        'country': country.country_name,
        'rent_or_sale_price': '₹ 1,50,00,000',
        'property_description': 'A beautiful luxury villa matching your dream lifestyle in India.',
        'featured_image': 'dummy_property.jpg',
        'user': broker
    }

    prop, created = Property.objects.get_or_create(property_id=prop_data['property_id'], defaults=prop_data)
    
    if created:
        print(f"- Property '{prop.property_title}' created successfully")
        
        # Ensure media directory exists
        media_path = os.path.join('media', 'propertyimages')
        os.makedirs(media_path, exist_ok=True)
        
        # Copy a placeholder image from static to media
        source_img = os.path.join('static', 'assets', 'images', 'slider', 'slide-bg', '7.jpg')
        dest_img = os.path.join(media_path, 'dummy_property.jpg')
        
        if os.path.exists(source_img):
            shutil.copy(source_img, dest_img)
            print("- Featured image copied to media/propertyimages/")
        else:
            print("- Warning: Source image for dummy property not found in assets.")
    else:
        print("- Property already exists.")

    print("\nDummy property seeding complete!")

if __name__ == '__main__':
    seed_property()
