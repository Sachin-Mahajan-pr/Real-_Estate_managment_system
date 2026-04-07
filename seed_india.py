import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rems_django.settings')
django.setup()

from core.models import Country, State, City

def seed_india():
    print("Seeding India location data...")
    
    # Create Country
    india, created = Country.objects.get_or_create(country_name='India')
    if created:
        print("- Country 'India' created")
    else:
        print("- Country 'India' already exists")

    # Mapping of States and their major Cities
    india_data = {
        'Maharashtra': ['Mumbai', 'Pune', 'Nagpur', 'Thane', 'Nashik'],
        'Delhi': ['New Delhi', 'Gurugram', 'Noida', 'Faridabad'],
        'Karnataka': ['Bengaluru', 'Mysuru', 'Mangaluru', 'Hubli'],
        'Gujarat': ['Ahmedabad', 'Surat', 'Vadodara', 'Rajkot'],
        'Tamil Nadu': ['Chennai', 'Coimbatore', 'Madurai', 'Trichy'],
        'Uttar Pradesh': ['Lucknow', 'Kanpur', 'Agra', 'Varanasi', 'Ghaziabad'],
        'Telangana': ['Hyderabad', 'Warangal', 'Nizamabad'],
        'Rajasthan': ['Jaipur', 'Jodhpur', 'Udaipur', 'Kota'],
        'West Bengal': ['Kolkata', 'Howrah', 'Siliguri', 'Durgapur'],
        'Kerala': ['Kochi', 'Thiruvananthapuram', 'Kozhikode', 'Thrissur'],
        'Punjab': ['Ludhiana', 'Amritsar', 'Chandigarh', 'Jalandhar'],
        'Madhya Pradesh': ['Bhopal', 'Indore', 'Gwalior', 'Jabalpur'],
        'Haryana': ['Panipat', 'Ambala', 'Karnal'],
        'Andhra Pradesh': ['Visakhapatnam', 'Vijayawada', 'Guntur', 'Nellore'],
        'Bihar': ['Patna', 'Gaya', 'Bhagalpur'],
    }

    for state_name, cities in india_data.items():
        state_obj, s_created = State.objects.get_or_create(country=india, state_name=state_name)
        if s_created:
            print(f"  + State '{state_name}' created")
        
        for city_name in cities:
            _, c_created = City.objects.get_or_create(country=india, state=state_obj, city_name=city_name)
            if c_created:
                print(f"    - City '{city_name}' added")

    print("\nIndia seeding complete!")

if __name__ == '__main__':
    seed_india()
