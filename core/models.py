from django.db import models
from django.utils import timezone

class Admin(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)
    admin_name = models.CharField(db_column='AdminName', max_length=120, null=True, blank=True)
    user_name = models.CharField(db_column='UserName', max_length=120, null=True, blank=True)
    mobile_number = models.BigIntegerField(db_column='MobileNumber', null=True, blank=True)
    email = models.CharField(db_column='Email', max_length=120, null=True, blank=True)
    password = models.CharField(db_column='Password', max_length=120, null=True, blank=True)
    admin_regdate = models.DateTimeField(db_column='AdminRegdate', auto_now_add=True)

    class Meta:
        db_table = 'tbladmin'
        verbose_name_plural = 'Admins'

class Country(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)
    country_name = models.CharField(db_column='CountryName', max_length=120, null=True, blank=True)
    enter_date = models.DateTimeField(db_column='EnterDate', auto_now=True)

    class Meta:
        db_table = 'tblcountry'
        verbose_name_plural = 'Countries'

class State(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)
    country = models.ForeignKey('Country', on_delete=models.CASCADE, db_column='CountryID', null=True, blank=True)
    state_name = models.CharField(db_column='StateName', max_length=120, null=True, blank=True)
    enter_date = models.DateTimeField(db_column='EnterDate', auto_now=True)

    class Meta:
        db_table = 'tblstate'

class City(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, db_column='CountryID', null=True, blank=True)
    state = models.ForeignKey(State, on_delete=models.CASCADE, db_column='StateID', null=True, blank=True)
    city_name = models.CharField(db_column='CityName', max_length=120, null=True, blank=True)
    enter_date = models.DateTimeField(db_column='EnterDate', auto_now=True)

    class Meta:
        db_table = 'tblcity'
        verbose_name_plural = 'Cities'

class UserProfile(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)
    full_name = models.CharField(db_column='FullName', max_length=120, null=True, blank=True)
    email = models.CharField(db_column='Email', max_length=120, null=True, blank=True)
    mobile_number = models.BigIntegerField(db_column='MobileNumber', null=True, blank=True)
    password = models.CharField(db_column='Password', max_length=120, null=True, blank=True)
    user_type = models.IntegerField(db_column='UserType', null=True, blank=True)
    posting_date = models.DateTimeField(db_column='PostingDate', auto_now_add=True, null=True, blank=True)
    aboutme = models.TextField(db_column='Aboutme', null=True, blank=True)
    user_image = models.CharField(db_column='UserImage', max_length=200, null=True, blank=True)
    updation_date = models.DateTimeField(db_column='UpdationDate', auto_now=True, null=True, blank=True)

    class Meta:
        db_table = 'tbluser'
        verbose_name_plural = 'User Profiles'

class PropertyType(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)
    property_type = models.CharField(db_column='PropertType', max_length=120, null=True, blank=True)
    enter_date = models.DateTimeField(db_column='EnterDate', auto_now_add=True, null=True, blank=True)

    class Meta:
        db_table = 'tblpropertytype'

class Property(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, db_column='UserID', null=True, blank=True)
    property_title = models.TextField(db_column='PropertyTitle', null=True, blank=True)
    property_description = models.TextField(db_column='PropertDescription', null=True, blank=True)
    type = models.CharField(db_column='Type', max_length=50, null=True, blank=True)
    status = models.CharField(db_column='Status', max_length=100, null=True, blank=True)
    location = models.CharField(db_column='Location', max_length=200, null=True, blank=True)
    bedrooms = models.CharField(db_column='Bedrooms', max_length=200, null=True, blank=True)
    bathrooms = models.CharField(db_column='Bathrooms', max_length=200, null=True, blank=True)
    floors = models.CharField(db_column='Floors', max_length=200, null=True, blank=True)
    garages = models.CharField(db_column='Garages', max_length=200, null=True, blank=True)
    area = models.CharField(db_column='Area', max_length=50, null=True, blank=True)
    size = models.CharField(db_column='Size', max_length=50, null=True, blank=True)
    rent_or_sale_price = models.CharField(db_column='RentorsalePrice', max_length=120, null=True, blank=True)
    before_price_label = models.CharField(db_column='BeforePricelabel', max_length=120, null=True, blank=True)
    after_price_label = models.CharField(db_column='AfterPricelabel', max_length=120, null=True, blank=True)
    property_id = models.CharField(db_column='PropertyID', max_length=120, null=True, blank=True)
    
    # Amenities (mapped to BooleanField as per requirements)
    center_cooling = models.BooleanField(db_column='CenterCooling', default=False)
    balcony = models.BooleanField(db_column='Balcony', default=False)
    pet_friendly = models.BooleanField(db_column='PetFriendly', default=False)
    barbeque = models.BooleanField(db_column='Barbeque', default=False)
    fire_alarm = models.BooleanField(db_column='FireAlarm', default=False)
    modern_kitchen = models.BooleanField(db_column='ModernKitchen', default=False)
    storage = models.BooleanField(db_column='Storage', default=False)
    dryer = models.BooleanField(db_column='Dryer', default=False)
    heating = models.BooleanField(db_column='Heating', default=False)
    pool = models.BooleanField(db_column='Pool', default=False)
    laundry = models.BooleanField(db_column='Laundry', default=False)
    sauna = models.BooleanField(db_column='Sauna', default=False)
    gym = models.BooleanField(db_column='Gym', default=False)
    elevator = models.BooleanField(db_column='Elevator', default=False)
    dish_washer = models.BooleanField(db_column='DishWasher', default=False)
    emergency_exit = models.BooleanField(db_column='EmergencyExit', default=False)
    
    featured_image = models.CharField(db_column='FeaturedImage', max_length=200, null=True, blank=True)
    gallery_image1 = models.CharField(db_column='GalleryImage1', max_length=200, null=True, blank=True)
    gallery_image2 = models.CharField(db_column='GalleryImage2', max_length=200, null=True, blank=True)
    gallery_image3 = models.CharField(db_column='GalleryImage3', max_length=200, null=True, blank=True)
    gallery_image4 = models.CharField(db_column='GalleryImage4', max_length=200, null=True, blank=True)
    gallery_image5 = models.CharField(db_column='GalleryImage5', max_length=200, null=True, blank=True)
    
    address = models.CharField(db_column='Address', max_length=200, null=True, blank=True)
    country = models.CharField(db_column='Country', max_length=200, null=True, blank=True)
    city = models.CharField(db_column='City', max_length=220, null=True, blank=True)
    state = models.CharField(db_column='State', max_length=200, null=True, blank=True)
    zip_code = models.CharField(db_column='ZipCode', max_length=200, null=True, blank=True)
    neighborhood = models.CharField(db_column='Neighborhood', max_length=200, null=True, blank=True)
    listing_date = models.DateTimeField(db_column='ListingDate', auto_now_add=True, null=True, blank=True)

    class Meta:
        db_table = 'tblproperty'
        verbose_name_plural = 'Properties'

class Enquiry(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)
    property = models.ForeignKey(Property, on_delete=models.CASCADE, db_column='PropertyID')
    full_name = models.CharField(db_column='FullName', max_length=200)
    email = models.CharField(db_column='Email', max_length=200)
    mobile_number = models.BigIntegerField(db_column='MobileNumber')
    message = models.TextField(db_column='Message')
    enquiry_number = models.CharField(db_column='EnquiryNumber', max_length=200)
    enquiry_date = models.DateTimeField(db_column='EnquiryDate', auto_now_add=True)
    status = models.CharField(db_column='Status', max_length=10, null=True, blank=True)
    remark = models.CharField(db_column='Remark', max_length=200, null=True, blank=True)
    remark_date = models.DateTimeField(db_column='RemarkDate', auto_now=True, null=True, blank=True)

    class Meta:
        db_table = 'tblenquiry'
        verbose_name_plural = 'Enquiries'

class Feedback(models.Model):
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, db_column='UserId')
    property = models.ForeignKey(Property, on_delete=models.CASCADE, db_column='PropertyId')
    user_remark = models.TextField(db_column='UserRemark')
    posting_date = models.DateTimeField(db_column='PostingDate', auto_now_add=True, null=True, blank=True)
    is_publish = models.BooleanField(db_column='Is_Publish', default=False)

    class Meta:
        db_table = 'tblfeedback'

class Page(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)
    page_type = models.CharField(db_column='PageType', max_length=120, null=True, blank=True)
    page_title = models.TextField(db_column='PageTitle', null=True, blank=True)
    page_description = models.TextField(db_column='PageDescription', null=True, blank=True)
    email = models.CharField(db_column='Email', max_length=120, null=True, blank=True)
    mobile_number = models.BigIntegerField(db_column='MobileNumber', null=True, blank=True)
    updation_date = models.DateTimeField(db_column='UpdationDate', auto_now=True, null=True, blank=True)

    class Meta:
        db_table = 'tblpage'
