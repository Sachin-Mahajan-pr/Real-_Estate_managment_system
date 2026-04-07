from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Admin, Property, UserProfile, Enquiry, Feedback, Page, State, City, Country, PropertyType
import hashlib

def md5_hash(text):
    return hashlib.md5(text.encode()).hexdigest()

def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = md5_hash(request.POST.get('password'))
        
        admin = Admin.objects.filter(user_name=username, password=password).first()
        if admin:
            request.session['remsaid'] = admin.id
            messages.success(request, 'Logged in successfully.')
            return redirect('admin_dashboard')
        else:
            messages.error(request, 'Invalid Details')
            
    return render(request, 'admin/login.html')

def admin_logout(request):
    if 'remsaid' in request.session:
        del request.session['remsaid']
    messages.success(request, 'Logged out successfully.')
    return redirect('admin_login')

def admin_dashboard(request):
    if 'remsaid' not in request.session:
        return redirect('admin_login')
        
    # Counters
    total_properties = Property.objects.count()
    total_users = UserProfile.objects.exclude(user_type=3).count() # Broker/Owner
    total_registered_users = UserProfile.objects.filter(user_type=3).count() # User
    total_enquiries = Enquiry.objects.count()
    total_unread_enquiries = Enquiry.objects.filter(status__isnull=True).count()
    total_read_enquiries = Enquiry.objects.exclude(status__isnull=True).count()
    
    context = {
        'total_properties': total_properties,
        'total_users': total_users,
        'total_registered_users': total_registered_users,
        'total_enquiries': total_enquiries,
        'total_unread_enquiries': total_unread_enquiries,
        'total_read_enquiries': total_read_enquiries,
    }
    return render(request, 'admin/dashboard.html', context)

def admin_profile(request):
    aid = request.session.get('remsaid')
    if not aid:
        return redirect('admin_login')
    
    admin = Admin.objects.filter(id=aid).first()
    if request.method == 'POST':
        admin.admin_name = request.POST.get('adminname')
        admin.mobile_number = request.POST.get('mobilenumber')
        admin.email = request.POST.get('email')
        admin.save()
        messages.success(request, 'Profile has been updated.')
        return redirect('admin_profile')
        
    return render(request, 'admin/admin_profile.html', {'admin': admin})

def admin_change_password(request):
    aid = request.session.get('remsaid')
    if not aid:
        return redirect('admin_login')
        
    if request.method == 'POST':
        current_password = md5_hash(request.POST.get('currentpassword'))
        new_password = md5_hash(request.POST.get('newpassword'))
        
        admin = Admin.objects.filter(id=aid, password=current_password).first()
        if admin:
            admin.password = new_password
            admin.save()
            messages.success(request, 'Password successfully changed.')
        else:
            messages.error(request, 'Current password is not correct.')
        return redirect('admin_change_password')
        
    return render(request, 'admin/change_password.html')

def manage_agents(request):
    if 'remsaid' not in request.session: return redirect('admin_login')
    users = UserProfile.objects.filter(user_type=1)
    return render(request, 'admin/manage_users.html', {'users': users, 'title': 'Manage Agents'})

def manage_owners(request):
    if 'remsaid' not in request.session: return redirect('admin_login')
    users = UserProfile.objects.filter(user_type=2)
    return render(request, 'admin/manage_users.html', {'users': users, 'title': 'Manage Owners'})

def manage_users(request):
    if 'remsaid' not in request.session: return redirect('admin_login')
    users = UserProfile.objects.filter(user_type=3)
    return render(request, 'admin/manage_users.html', {'users': users, 'title': 'Manage Users'})

def view_user_detail(request, id):
    if 'remsaid' not in request.session: return redirect('admin_login')
    user = UserProfile.objects.filter(id=id).first()
    return render(request, 'admin/view_user_detail.html', {'user': user})

def listed_properties(request):
    if 'remsaid' not in request.session: return redirect('admin_login')
    properties = Property.objects.all().order_by('-listing_date')
    return render(request, 'admin/listed_properties.html', {'properties': properties})

def search_property(request):
    if 'remsaid' not in request.session: return redirect('admin_login')
    query = request.GET.get('searchdata', '')
    properties = []
    if query:
        properties = Property.objects.filter(property_title__icontains=query) | Property.objects.filter(property_id__icontains=query)
    return render(request, 'admin/search_property.html', {'properties': properties, 'query': query})

def admin_property_detail(request, id):
    if 'remsaid' not in request.session: return redirect('admin_login')
    prop = Property.objects.filter(id=id).first()
    return render(request, 'admin/view_property_detail.html', {'property': prop})

# Enquiry Management
def manage_enquiries(request, status_type):
    if 'remsaid' not in request.session: return redirect('admin_login')
    if status_type == 'new':
        enquiries = Enquiry.objects.filter(status__isnull=True)
        title = 'New Enquiries'
    else:
        enquiries = Enquiry.objects.exclude(status__isnull=True)
        title = 'Answered Enquiries'
    return render(request, 'admin/manage_enquiries.html', {'enquiries': enquiries, 'title': title})

def admin_view_enquiry(request, id):
    if 'remsaid' not in request.session: return redirect('admin_login')
    enquiry = Enquiry.objects.filter(id=id).first()
    if request.method == 'POST':
        enquiry.remark = request.POST.get('remark')
        enquiry.status = request.POST.get('status')
        enquiry.save()
        messages.success(request, 'Enquiry has been updated.')
        return redirect('admin_view_enquiry', id=id)
    return render(request, 'admin/view_enquiry.html', {'enquiry': enquiry})

# Review Management
def manage_reviews(request, status_type):
    if 'remsaid' not in request.session: return redirect('admin_login')
    if status_type == 'new':
        reviews = Feedback.objects.filter(is_publish=False)
        title = 'New Reviews'
    else:
        reviews = Feedback.objects.filter(is_publish=True)
        title = 'Approved Reviews'
    return render(request, 'admin/manage_reviews.html', {'reviews': reviews, 'title': title})

def approve_review(request, id):
    if 'remsaid' not in request.session: return redirect('admin_login')
    Feedback.objects.filter(id=id).update(is_publish=True)
    messages.success(request, 'Review approved.')
    return redirect('manage_reviews', status_type='new')

def delete_review(request, id):
    if 'remsaid' not in request.session: return redirect('admin_login')
    Feedback.objects.filter(id=id).delete()
    messages.success(request, 'Review deleted.')
    return redirect('manage_reviews', status_type='new')

# Master Data Management
def manage_property_type(request):
    if 'remsaid' not in request.session: return redirect('admin_login')
    types = PropertyType.objects.all()
    if request.method == 'GET' and 'delid' in request.GET:
        PropertyType.objects.filter(id=request.GET.get('delid')).delete()
        messages.success(request, 'Data deleted.')
        return redirect('manage_property_type')
    return render(request, 'admin/manage_property_type.html', {'types': types})

def add_property_type(request):
    if 'remsaid' not in request.session: return redirect('admin_login')
    if request.method == 'POST':
        PropertyType.objects.create(property_type=request.POST.get('protype'))
        messages.success(request, 'Property type added.')
        return redirect('add_property_type')
    return render(request, 'admin/add_property_type.html')

def edit_property_type(request, id):
    if 'remsaid' not in request.session: return redirect('admin_login')
    ptype = PropertyType.objects.filter(id=id).first()
    if request.method == 'POST':
        ptype.property_type = request.POST.get('protype')
        ptype.save()
        messages.success(request, 'Property type updated.')
        return redirect('manage_property_type')
    return render(request, 'admin/edit_property_type.html', {'type': ptype})

def manage_city(request):
    if 'remsaid' not in request.session: return redirect('admin_login')
    cities = City.objects.all()
    if request.method == 'GET' and 'delid' in request.GET:
        City.objects.filter(id=request.GET.get('delid')).delete()
        messages.success(request, 'Data deleted.')
        return redirect('manage_city')
    return render(request, 'admin/manage_city.html', {'cities': cities})

def add_city(request):
    if 'remsaid' not in request.session: return redirect('admin_login')
    if request.method == 'POST':
        state_obj = State.objects.get(id=request.POST.get('state'))
        City.objects.create(
            state=state_obj, 
            country=state_obj.country, 
            city_name=request.POST.get('cityname')
        )
        messages.success(request, 'City added.')
        return redirect('add_city')
    countries = Country.objects.all()
    states = State.objects.all()
    return render(request, 'admin/add_city.html', {'states': states, 'countries': countries})

def edit_city(request, id):
    if 'remsaid' not in request.session: return redirect('admin_login')
    city = City.objects.filter(id=id).first()
    if request.method == 'POST':
        city.state_id = request.POST.get('state')
        city.city_name = request.POST.get('cityname')
        city.save()
        messages.success(request, 'City updated.')
        return redirect('manage_city')
    countries = Country.objects.all()
    states = State.objects.all()
    return render(request, 'admin/edit_city.html', {'city': city, 'states': states, 'countries': countries})

def manage_country(request):
    if 'remsaid' not in request.session: return redirect('admin_login')
    countries = Country.objects.all()
    if request.method == 'GET' and 'delid' in request.GET:
        Country.objects.filter(id=request.GET.get('delid')).delete()
        messages.success(request, 'Data deleted.')
        return redirect('manage_country')
    return render(request, 'admin/manage_country.html', {'countries': countries})

def add_country(request):
    if 'remsaid' not in request.session: return redirect('admin_login')
    if request.method == 'POST':
        Country.objects.create(country_name=request.POST.get('countname'))
        messages.success(request, 'Country added.')
        return redirect('add_country')
    return render(request, 'admin/add_country.html')

def edit_country(request, id):
    if 'remsaid' not in request.session: return redirect('admin_login')
    country = Country.objects.filter(id=id).first()
    if request.method == 'POST':
        country.country_name = request.POST.get('countname')
        country.save()
        messages.success(request, 'Country updated.')
        return redirect('manage_country')
    return render(request, 'admin/edit_country.html', {'country': country})

def manage_state(request):
    if 'remsaid' not in request.session: return redirect('admin_login')
    states = State.objects.all()
    if request.method == 'GET' and 'delid' in request.GET:
        State.objects.filter(id=request.GET.get('delid')).delete()
        messages.success(request, 'Data deleted.')
        return redirect('manage_state')
    return render(request, 'admin/manage_state.html', {'states': states})

def add_state(request):
    if 'remsaid' not in request.session: return redirect('admin_login')
    countries = Country.objects.all()
    if request.method == 'POST':
        State.objects.create(country_id=request.POST.get('country'), state_name=request.POST.get('statename'))
        messages.success(request, 'State added.')
        return redirect('add_state')
    return render(request, 'admin/add_state.html', {'countries': countries})

def edit_state(request, id):
    if 'remsaid' not in request.session: return redirect('admin_login')
    state = State.objects.filter(id=id).first()
    if request.method == 'POST':
        state.country_id = request.POST.get('country')
        state.state_name = request.POST.get('statename')
        state.save()
        messages.success(request, 'State updated.')
        return redirect('manage_state')
    countries = Country.objects.all()
    return render(request, 'admin/edit_state.html', {'state': state, 'countries': countries})

# Page Management
def page_management(request, page_type):
    if 'remsaid' not in request.session: return redirect('admin_login')
    page = Page.objects.filter(page_type=page_type).first()
    if request.method == 'POST':
        page.page_title = request.POST.get('pagetitle')
        page.page_description = request.POST.get('pagedes')
        if page_type == 'contactus':
            page.email = request.POST.get('email')
            page.mobile_number = request.POST.get('mobnum')
        page.save()
        messages.success(request, 'Page has been updated.')
        return redirect('page_management', page_type=page_type)
    
    template = 'admin/about_us.html' if page_type == 'aboutus' else 'admin/contact_us.html'
    return render(request, template, {'page': page})

# Reports
def reports(request):
    if 'remsaid' not in request.session: return redirect('admin_login')
    return render(request, 'admin/reports.html')

def report_details(request):
    if 'remsaid' not in request.session: return redirect('admin_login')
    from_date = request.GET.get('fromdate')
    to_date = request.GET.get('todate')
    
    properties = Property.objects.filter(listing_date__range=[from_date, to_date])
    
    return render(request, 'admin/report_details.html', {
        'properties': properties, 
        'from_date': from_date, 
        'to_date': to_date
    })
