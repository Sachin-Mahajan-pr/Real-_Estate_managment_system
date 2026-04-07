import hashlib
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Count
from .models import Property, City, PropertyType, UserProfile, Page

def md5_hash(text):
    return hashlib.md5(text.encode()).hexdigest()

def index(request):
    # Fetch random 9 properties for homepage
    recent_properties = Property.objects.order_by('?')[:9]
    
    # Fetch distinct cities for search form
    cities = Property.objects.values('city').distinct()
    
    # Fetch distinct property types for search form
    property_types = Property.objects.values('type').distinct()
    
    # Fetch distinct statuses for search form
    statuses = Property.objects.values('status').distinct()

    context = {
        'recent_properties': recent_properties,
        'cities': cities,
        'property_types': property_types,
        'statuses': statuses,
        'header_type': 'transparent',
    }
    return render(request, 'public/index.html', context)

def user_login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = md5_hash(request.POST.get('password'))
        # Check login
        user = UserProfile.objects.filter(email=email, password=password).first()
        if user:
            request.session['ut'] = user.user_type
            request.session['remsuid'] = user.id
            request.session['uemail'] = user.email
            messages.success(request, 'Logged in successfully.')
        else:
            messages.error(request, 'Invalid Details')
    return redirect('index')

def user_signup(request):
    if request.method == 'POST':
        fname = request.POST.get('fullname')
        mobno = request.POST.get('mobilenumber')
        email = request.POST.get('email')
        usertype = request.POST.get('usertype')
        password = md5_hash(request.POST.get('password'))
        
        # Check if email exists
        if UserProfile.objects.filter(email=email).exists():
            messages.error(request, 'This email already associated with another account')
        else:
            UserProfile.objects.create(
                full_name=fname,
                email=email,
                mobile_number=mobno,
                password=password,
                user_type=usertype
            )
            messages.success(request, 'You have successfully registered')
    return redirect('index')

def forgot_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        mobile = request.POST.get('mobilenumber')
        user = UserProfile.objects.filter(email=email, mobile_number=mobile).first()
        if user:
            return render(request, 'public/forgot_password.html', {'user': user, 'is_reset': True})
        else:
            messages.error(request, 'Invalid Details')
    return render(request, 'public/forgot_password.html')

def reset_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        mobile = request.POST.get('mobilenumber')
        new_password = md5_hash(request.POST.get('newpassword'))
        
        user = UserProfile.objects.filter(email=email, mobile_number=mobile).first()
        if user:
            user.password = new_password
            user.save()
            messages.success(request, 'Password successfully reset. Please login.')
            return redirect('index')
        else:
            messages.error(request, 'Invalid Details')
            
    return render(request, 'public/forgot_password.html', {'is_reset': True})

import random
from django.shortcuts import get_object_or_404
from .models import Enquiry, Feedback

def property_detail(request, id):
    property_obj = get_object_or_404(Property, id=id)
    
    # Handle Enquiry
    if request.method == 'POST' and 'submit' in request.POST:
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        mobilenumber = request.POST.get('mobnum')
        message = request.POST.get('message')
        enquirynumber = str(random.randint(100000000, 999999999))
        
        Enquiry.objects.create(
            property_id=id,
            full_name=fullname,
            email=email,
            mobile_number=mobilenumber,
            message=message,
            enquiry_number=enquirynumber
        )
        messages.success(request, f'Your enquiry successfully sent. Your Enquiry number is {enquirynumber}')
        return redirect('properties_grid')
        
    # Handle Review
    if request.method == 'POST' and 'submitreview' in request.POST:
        uid = request.session.get('remsuid')
        if not uid:
            messages.error(request, 'Login required for publish review')
        else:
            review = request.POST.get('reviewcomment')
            Feedback.objects.create(
                user_id=uid,
                property_id=id,
                user_remark=review
            )
            messages.success(request, 'Your review successfully submitted, after review it will publish')
            return redirect('properties_grid')
            
    # Fetch agent/owner
    agent = None
    if property_obj.user_id:
        agent = UserProfile.objects.filter(id=property_obj.user_id).first()
        
    # Fetch Reviews
    reviews = Feedback.objects.filter(property_id=id, is_publish=1)
    
    # Similar Properties
    similar_properties = Property.objects.order_by('?')[:9]
    
    # Check if user is logged in to prepopulate enquiry form
    uid = request.session.get('remsuid')
    current_user = None
    if uid:
        current_user = UserProfile.objects.filter(id=uid).first()
    
    context = {
        'property': property_obj,
        'agent': agent,
        'reviews': reviews,
        'similar_properties': similar_properties,
        'current_user': current_user
    }
    return render(request, 'public/property_detail.html', context)

def submit_enquiry(request, id):
    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        mobilenumber = request.POST.get('mobnum')
        message = request.POST.get('message')
        enquirynumber = str(random.randint(100000000, 999999999))
        
        Enquiry.objects.create(
            property_id=id,
            full_name=fullname,
            email=email,
            mobile_number=mobilenumber,
            message=message,
            enquiry_number=enquirynumber
        )
        messages.success(request, f'Your enquiry successfully sent. Your Enquiry number is {enquirynumber}')
        
    return redirect('property_detail', id=id)

from django.core.paginator import Paginator

def get_sidebar_data():
    cities = Property.objects.values('city').distinct()
    property_types = Property.objects.values('type').distinct()
    statuses = Property.objects.values('status').distinct()
    return cities, property_types, statuses

def properties_grid(request):
    cities, property_types, statuses = get_sidebar_data()
    properties_list = Property.objects.all().order_by('-listing_date')
    
    # Apply Filters from query params
    ptype = request.GET.get('type')
    pstatus = request.GET.get('status')
    pcity = request.GET.get('city')
    
    if ptype:
        properties_list = properties_list.filter(type=ptype)
    if pstatus:
        properties_list = properties_list.filter(status=pstatus)
    if pcity:
        properties_list = properties_list.filter(city=pcity)
    
    paginator = Paginator(properties_list, 8) 
    page_number = request.GET.get('pageno', 1)
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'cities': cities,
        'property_types': property_types,
        'statuses': statuses,
        'is_search': False,
        'ptype': ptype,
        'pstatus': pstatus,
        'pcity': pcity
    }
    return render(request, 'public/properties_grid.html', context)

def citywise_properties(request, city):
    cities, property_types, statuses = get_sidebar_data()
    properties_list = Property.objects.filter(city=city).order_by('-listing_date')
    
    paginator = Paginator(properties_list, 8)
    page_number = request.GET.get('pageno', 1)
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'cities': cities,
        'property_types': property_types,
        'statuses': statuses,
        'is_search': False,
        'pcity': city,
        'title': f'Properties in {city}'
    }
    return render(request, 'public/properties_grid.html', context)

def statuswise_properties(request, status):
    cities, property_types, statuses = get_sidebar_data()
    properties_list = Property.objects.filter(status=status).order_by('-listing_date')
    
    paginator = Paginator(properties_list, 8)
    page_number = request.GET.get('pageno', 1)
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'cities': cities,
        'property_types': property_types,
        'statuses': statuses,
        'is_search': False,
        'pstatus': status,
        'title': f'Properties for {status}'
    }
    return render(request, 'public/properties_grid.html', context)

def typewise_properties(request, type_val):
    cities, property_types, statuses = get_sidebar_data()
    properties_list = Property.objects.filter(type=type_val).order_by('-listing_date')
    
    paginator = Paginator(properties_list, 8)
    page_number = request.GET.get('pageno', 1)
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'cities': cities,
        'property_types': property_types,
        'statuses': statuses,
        'is_search': False,
        'ptype': type_val,
        'title': f'{type_val} Properties'
    }
    return render(request, 'public/properties_grid.html', context)

def calculator(request):
    results = None
    if request.method == 'POST':
        sprice = float(request.POST.get('saleprice', 0))
        dprice = float(request.POST.get('downpayment', 0))
        term = float(request.POST.get('term', 0))
        irate = float(request.POST.get('interestrate', 0))
        
        terminmonth = term * 12
        actualprice = sprice - dprice
        monthly_rate = (irate / 100) / 12
        
        if monthly_rate > 0:
            emi = (actualprice * monthly_rate * (1 + monthly_rate)**terminmonth) / ((1 + monthly_rate)**terminmonth - 1)
        else:
            emi = actualprice / terminmonth if terminmonth > 0 else 0
            
        pricewithinterest = emi * terminmonth
        interest = pricewithinterest - actualprice
        
        results = {
            'sprice': sprice,
            'dprice': dprice,
            'actualprice': actualprice,
            'term': term,
            'irate': irate,
            'interest': interest,
            'pricewithinterest': pricewithinterest,
            'emi': emi
        }
        
    return render(request, 'public/calculator.html', {'results': results})

def property_search(request):
    cities, property_types, statuses = get_sidebar_data()
    properties_list = None
    
    if request.method == 'POST':
        city = request.POST.get('city')
        ptype = request.POST.get('type')
        status = request.POST.get('status')
        
        properties_list = Property.objects.all()
        if city:
            properties_list = properties_list.filter(city=city)
        if ptype:
            properties_list = properties_list.filter(type=ptype)
        if status:
            properties_list = properties_list.filter(status=status)
        
        properties_list = properties_list.order_by('-listing_date')
    
    context = {
        'properties_list': properties_list,
        'cities': cities,
        'property_types': property_types,
        'statuses': statuses,
        'is_search': True
    }
    return render(request, 'public/properties_grid.html', context)
    
from django.http import JsonResponse
from .models import Country, State, City

def get_states(request, country_id):
    """AJAX endpoint to get states for a specific country."""
    states = list(State.objects.filter(country_id=country_id).values('id', 'state_name'))
    return JsonResponse(states, safe=False)

def get_cities(request, state_id):
    """AJAX endpoint to get cities for a specific state."""
    cities = list(City.objects.filter(state_id=state_id).values('id', 'city_name'))
    return JsonResponse(cities, safe=False)

def add_property(request):
    uid = request.session.get('remsuid')
    ut = request.session.get('ut')
    
    # In PHP: if(strlen($_SESSION['remsuid']==0 || $_SESSION['ut']==3))
    if not uid or ut == 3:
        messages.error(request, 'Please login as Agent/Broker or Owner to add property.')
        return redirect('index') # Or logout as in original code
        
    if request.method == 'POST':
        from django.core.files.storage import FileSystemStorage
        import time
        fs = FileSystemStorage(location='media/propertyimages/')
        
        # Gather POST data
        protitle = request.POST.get('propertytitle')
        prodec = request.POST.get('propertydescription')
        type_val = request.POST.get('selecttype')
        status = request.POST.get('status')
        location = request.POST.get('location')
        bedrooms = request.POST.get('bedrooms')
        bathrooms = request.POST.get('bathrooms')
        floors = request.POST.get('floors')
        garages = request.POST.get('garages')
        area = request.POST.get('area')
        size = request.POST.get('size')
        srprice = request.POST.get('salerentprice')
        beforepricelabel = request.POST.get('beforepricelabel')
        afterpricelabel = request.POST.get('afterpricelabel')
        proid = str(random.randint(100000000, 999999999))
        
        # Checkboxes (in PHP these return "1" if checked, missing if not)
        ccolling = request.POST.get('centercolling') == '1'
        balcony = request.POST.get('balcony') == '1'
        petfrndly = request.POST.get('petfrndly') == '1'
        barbeque = request.POST.get('barbeque') == '1'
        firealarm = request.POST.get('firealarm') == '1'
        modkitchen = request.POST.get('modkitchen') == '1'
        storage = request.POST.get('storage') == '1'
        dryer = request.POST.get('dryer') == '1'
        heating = request.POST.get('heating') == '1'
        pool = request.POST.get('pool') == '1'
        laundry = request.POST.get('laundry') == '1'
        sauna = request.POST.get('sauna') == '1'
        gym = request.POST.get('gym') == '1'
        elevator = request.POST.get('elevator') == '1'
        dishwasher = request.POST.get('dishwasher') == '1'
        eexit = request.POST.get('eexit') == '1'
        
        address = request.POST.get('address')
        country = request.POST.get('country')
        city = request.POST.get('city')
        state = request.POST.get('state')
        zipcode = request.POST.get('zipcode')
        neighborhood = request.POST.get('neighborhood')
        
        # File handling
        files_keys = ['featuredimage', 'galleryimage1', 'galleryimage2', 'galleryimage3', 'galleryimage4', 'galleryimage5']
        saved_file_names = {}
        for key in files_keys:
            if key in request.FILES:
                upload = request.FILES[key]
                # Mimic PHP naming: MD5 + timestamp + extension
                ext = upload.name.split('.')[-1].lower()
                new_name = f"{hashlib.md5(upload.name.encode()).hexdigest()}{int(time.time())}.{ext}"
                filename = fs.save(new_name, upload)
                saved_file_names[key] = filename
            else:
                saved_file_names[key] = ""
                
        # Create Property
        Property.objects.create(
            user_id=uid,
            property_title=protitle,
            property_description=prodec,
            type=type_val,
            status=status,
            location=location,
            bedrooms=bedrooms,
            bathrooms=bathrooms,
            floors=floors,
            garages=garages,
            area=area,
            size=size,
            rent_or_sale_price=srprice,
            before_price_label=beforepricelabel,
            after_price_label=afterpricelabel,
            property_id=proid,
            
            center_cooling=ccolling,
            balcony=balcony,
            pet_friendly=petfrndly,
            barbeque=barbeque,
            fire_alarm=firealarm,
            modern_kitchen=modkitchen,
            storage=storage,
            dryer=dryer,
            heating=heating,
            pool=pool,
            laundry=laundry,
            sauna=sauna,
            gym=gym,
            elevator=elevator,
            dish_washer=dishwasher,
            emergency_exit=eexit,
            
            featured_image=saved_file_names.get('featuredimage', ''),
            gallery_image1=saved_file_names.get('galleryimage1', ''),
            gallery_image2=saved_file_names.get('galleryimage2', ''),
            gallery_image3=saved_file_names.get('galleryimage3', ''),
            gallery_image4=saved_file_names.get('galleryimage4', ''),
            gallery_image5=saved_file_names.get('galleryimage5', ''),
            
            address=address,
            country=country,
            city=city,
            state=state,
            zip_code=zipcode,
            neighborhood=neighborhood
        )
        
        messages.success(request, 'Property detail has been added.')
        return redirect('add_property')
        
    contexts = {
        'property_types': PropertyType.objects.all(),
        'countries': Country.objects.all(),
    }
    return render(request, 'public/add_property.html', contexts)

def my_properties(request):
    uid = request.session.get('remsuid')
    ut = request.session.get('ut')
    
    if not uid or ut == 3:
        return redirect('index')
        
    if request.method == 'GET' and 'del' in request.GET:
        prop_id = request.GET.get('id')
        Property.objects.filter(id=prop_id, user_id=uid).delete()
        messages.success(request, 'Data Deleted')
        return redirect('my_properties')
        
    properties = Property.objects.filter(user_id=uid)
    return render(request, 'public/my_properties.html', {'properties': properties})

def edit_property(request, id):
    uid = request.session.get('remsuid')
    ut = request.session.get('ut')
    
    if not uid or ut == 3:
        return redirect('index')
        
    prop = get_object_or_404(Property, id=id, user_id=uid)
    
    if request.method == 'POST':
        prop.property_title = request.POST.get('propertytitle')
        prop.property_description = request.POST.get('propertydescription')
        prop.type = request.POST.get('selecttype')
        prop.status = request.POST.get('status')
        prop.location = request.POST.get('location')
        prop.bedrooms = request.POST.get('bedrooms')
        prop.bathrooms = request.POST.get('bathrooms')
        prop.floors = request.POST.get('floors')
        prop.garages = request.POST.get('garages')
        prop.area = request.POST.get('area')
        prop.size = request.POST.get('size')
        prop.rent_or_sale_price = request.POST.get('salerentprice')
        prop.before_price_label = request.POST.get('beforepricelabel')
        prop.after_price_label = request.POST.get('afterpricelabel')
        
        prop.center_cooling = request.POST.get('centercolling') == '1'
        prop.balcony = request.POST.get('balcony') == '1'
        prop.pet_friendly = request.POST.get('petfrndly') == '1'
        prop.barbeque = request.POST.get('barbeque') == '1'
        prop.fire_alarm = request.POST.get('firealarm') == '1'
        prop.modern_kitchen = request.POST.get('modkitchen') == '1'
        prop.storage = request.POST.get('storage') == '1'
        prop.dryer = request.POST.get('dryer') == '1'
        prop.heating = request.POST.get('heating') == '1'
        prop.pool = request.POST.get('pool') == '1'
        prop.laundry = request.POST.get('laundry') == '1'
        prop.sauna = request.POST.get('sauna') == '1'
        prop.gym = request.POST.get('gym') == '1'
        prop.elevator = request.POST.get('elevator') == '1'
        prop.dish_washer = request.POST.get('dishwasher') == '1'
        prop.emergency_exit = request.POST.get('eexit') == '1'
        
        prop.address = request.POST.get('address')
        prop.country = request.POST.get('country')
        prop.city = request.POST.get('city')
        prop.state = request.POST.get('state')
        prop.zip_code = request.POST.get('zipcode')
        prop.neighborhood = request.POST.get('neighborhood')
        
        prop.save()
        messages.success(request, 'Property detail has been updated.')
        return redirect('edit_property', id=id)
        
    contexts = {
        'property': prop,
        'property_types': PropertyType.objects.all(),
        'countries': Country.objects.all(),
        'states': State.objects.filter(country_id=prop.country) if prop.country else [],
        'cities': City.objects.filter(state_id=prop.state) if prop.state else [],
    }
    return render(request, 'public/edit_property.html', contexts)

def about(request):
    page = Page.objects.filter(page_type='aboutus').first()
    return render(request, 'public/about.html', {'page': page})

def contact(request):
    page = Page.objects.filter(page_type='contactus').first()
    return render(request, 'public/contact.html', {'page': page})

def user_logout(request):
    request.session.flush()
    messages.success(request, 'You have successfully logged out.')
    return redirect('index')

def user_profile(request):
    uid = request.session.get('remsuid')
    if not uid:
        return redirect('index')
    
    user = UserProfile.objects.filter(id=uid).first()
    if request.method == 'POST':
        user.full_name = request.POST.get('fullname')
        user.mobile_number = request.POST.get('mobilenumber')
        user.aboutme = request.POST.get('aboutme')
        if 'userimage' in request.FILES:
            from django.core.files.storage import FileSystemStorage
            import time, hashlib
            fs = FileSystemStorage(location='media/propertyimages/')
            upload = request.FILES['userimage']
            ext = upload.name.split('.')[-1].lower()
            new_name = f"{hashlib.md5(upload.name.encode()).hexdigest()}{int(time.time())}.{ext}"
            filename = fs.save(new_name, upload)
            user.user_image = filename
        user.save()
        messages.success(request, 'Profile has been updated.')
        return redirect('user_profile')
        
    return render(request, 'public/user_profile.html', {'user': user})

def change_password(request):
    uid = request.session.get('remsuid')
    if not uid:
        return redirect('index')
        
    if request.method == 'POST':
        current_password = md5_hash(request.POST.get('currentpassword'))
        new_password = md5_hash(request.POST.get('newpassword'))
        
        user = UserProfile.objects.filter(id=uid, password=current_password).first()
        if user:
            user.password = new_password
            user.save()
            messages.success(request, 'Password successfully changed.')
        else:
            messages.error(request, 'Current password is not correct.')
        return redirect('change_password')
        
    return render(request, 'public/change_password.html')

def enquiry_status(request):
    uid = request.session.get('remsuid')
    if not uid:
        return redirect('index')
    
    uemail = request.session.get('uemail')
    enquiries = Enquiry.objects.filter(email=uemail)
    
    return render(request, 'public/enquiry_status.html', {'enquiries': enquiries})

def view_enquiry_detail(request, id):
    uid = request.session.get('remsuid')
    if not uid:
        return redirect('index')
    
    enquiry = get_object_or_404(Enquiry, id=id)
    prop = Property.objects.filter(id=enquiry.property_id).first()
    
    user_type = request.session.get('ut')
    uemail = request.session.get('uemail')
    
    # Security: check if sender, or property owner
    is_owner = prop and str(prop.user_id) == str(uid)
    if enquiry.email != uemail and not is_owner:
        return redirect('index')
        
    if request.method == 'POST' and 'submit' in request.POST:
        if is_owner:
            status = request.POST.get('status')
            remark = request.POST.get('remark')
            enquiry.status = status
            enquiry.remark = remark
            enquiry.save()
            messages.success(request, 'Remark and Status have been updated.')
            
    return render(request, 'public/view_enquiry_detail.html', {
        'enquiry': enquiry, 'prop': prop, 'is_owner': is_owner
    })

def received_enquiry(request):
    uid = request.session.get('remsuid')
    if not uid or request.session.get('ut') == 3:
        return redirect('index')
        
    properties = Property.objects.filter(user_id=uid).values_list('id', flat=True)
    enquiries = Enquiry.objects.filter(property_id__in=properties, status__isnull=True)
    
    return render(request, 'public/received_enquiry.html', {'enquiries': enquiries, 'title': 'Received Enquiry'})

def answered_enquiry(request):
    uid = request.session.get('remsuid')
    if not uid or request.session.get('ut') == 3:
        return redirect('index')
        
    properties = Property.objects.filter(user_id=uid).values_list('id', flat=True)
    enquiries = Enquiry.objects.filter(property_id__in=properties).exclude(status__isnull=True)
    
    return render(request, 'public/received_enquiry.html', {'enquiries': enquiries, 'title': 'Answered Enquiry'})

def change_image(request, id, img_type):
    uid = request.session.get('remsuid')
    if not uid:
        return redirect('index')
        
    prop = get_object_or_404(Property, id=id, user_id=uid)
    
    if request.method == 'POST':
        from django.core.files.storage import FileSystemStorage
        import time
        fs = FileSystemStorage(location='media/propertyimages/')
        
        if 'new_image' in request.FILES:
            upload = request.FILES['new_image']
            ext = upload.name.split('.')[-1].lower()
            new_name = f"{hashlib.md5(upload.name.encode()).hexdigest()}{int(time.time())}.{ext}"
            filename = fs.save(new_name, upload)
            
            if img_type == 'featured':
                prop.featured_image = filename
            elif img_type == 'gallery1':
                prop.gallery_image1 = filename
            elif img_type == 'gallery2':
                prop.gallery_image2 = filename
            elif img_type == 'gallery3':
                prop.gallery_image3 = filename
            elif img_type == 'gallery4':
                prop.gallery_image4 = filename
            elif img_type == 'gallery5':
                prop.gallery_image5 = filename
                
            prop.save()
            messages.success(request, 'Property Image has been updated.')
            
    # Map image type to current value and display name
    img_map = {
        'featured': (prop.featured_image, 'Featured Image'),
        'gallery1': (prop.gallery_image1, 'Gallery Image 1'),
        'gallery2': (prop.gallery_image2, 'Gallery Image 2'),
        'gallery3': (prop.gallery_image3, 'Gallery Image 3'),
        'gallery4': (prop.gallery_image4, 'Gallery Image 4'),
        'gallery5': (prop.gallery_image5, 'Gallery Image 5'),
    }
    current_img, display_name = img_map.get(img_type, (None, ''))
    
    return render(request, 'public/change_image.html', {
        'property': prop,
        'current_img': current_img,
        'display_name': display_name,
        'img_type': img_type
    })

# Custom Error Handlers
def handler404(request, exception):
    return render(request, '404.html', status=404)

def handler500(request):
    return render(request, '500.html', status=500)
