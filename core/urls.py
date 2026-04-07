from django.urls import path
from . import views, admin_views

urlpatterns = [
    # Public URLs
    path('', views.index, name='index'),
    path('login/', views.user_login, name='user_login'),
    path('signup/', views.user_signup, name='user_signup'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('properties/', views.properties_grid, name='properties_grid'),
    path('properties/search/', views.property_search, name='property_search'),
    path('property/<int:id>/', views.property_detail, name='property_detail'),
    path('property/<int:id>/enquiry/', views.submit_enquiry, name='submit_enquiry'),
    path('properties/city/<str:city>/', views.citywise_properties, name='citywise_properties'),
    path('properties/status/<str:status>/', views.statuswise_properties, name='statuswise_properties'),
    path('properties/type/<str:type_val>/', views.typewise_properties, name='typewise_properties'),
    path('calculator/', views.calculator, name='calculator'),
    path('property/add/', views.add_property, name='add_property'),
    path('property/<int:id>/edit/', views.edit_property, name='edit_property'),
    path('my-properties/', views.my_properties, name='my_properties'),
    path('profile/', views.user_profile, name='user_profile'),
    path('profile/change-password/', views.change_password, name='change_password'),
    path('enquiries/', views.enquiry_status, name='enquiry_status'),
    path('enquiry/<int:id>/', views.view_enquiry_detail, name='view_enquiry_detail'),
    path('received-enquiry/', views.received_enquiry, name='received_enquiry'),
    path('answered-enquiry/', views.answered_enquiry, name='answered_enquiry'),
    path('property/<int:id>/change-image/<str:img_type>/', views.change_image, name='change_image'),
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    path('reset-password/', views.reset_password, name='reset_password'),
    path('logout/', views.user_logout, name='user_logout'),
    path('api/states/<int:country_id>/', views.get_states, name='get_states'),
    path('api/cities/<int:state_id>/', views.get_cities, name='get_cities'),

    # Admin Panel URLs
    path('admin-panel/login/', admin_views.admin_login, name='admin_login'),
    path('admin-panel/dashboard/', admin_views.admin_dashboard, name='admin_dashboard'),
    path('admin-panel/logout/', admin_views.admin_logout, name='admin_logout'),
    path('admin-panel/profile/', admin_views.admin_profile, name='admin_profile'),
    path('admin-panel/change-password/', admin_views.admin_change_password, name='admin_change_password'),
    
    # User Management
    path('admin-panel/manage-agents/', admin_views.manage_agents, name='manage_agents'),
    path('admin-panel/manage-owners/', admin_views.manage_owners, name='manage_owners'),
    path('admin-panel/manage-users/', admin_views.manage_users, name='manage_users'),
    path('admin-panel/user/<int:id>/', admin_views.view_user_detail, name='admin_view_user_detail'),
    
    # Property Management
    path('admin-panel/properties/', admin_views.listed_properties, name='listed_properties'),
    path('admin-panel/property/search/', admin_views.search_property, name='admin_search_property'),
    path('admin-panel/property/<int:id>/', admin_views.admin_property_detail, name='admin_property_detail'),
    
    # Enquiry Management
    path('admin-panel/enquiries/<str:status_type>/', admin_views.manage_enquiries, name='manage_enquiries'),
    path('admin-panel/enquiry/<int:id>/', admin_views.admin_view_enquiry, name='admin_view_enquiry'),
    
    # Review Management
    path('admin-panel/reviews/<str:status_type>/', admin_views.manage_reviews, name='manage_reviews'),
    path('admin-panel/review/<int:id>/approve/', admin_views.approve_review, name='approve_review'),
    path('admin-panel/review/<int:id>/delete/', admin_views.delete_review, name='delete_review'),
    
    # Master Data
    path('admin-panel/property-types/', admin_views.manage_property_type, name='manage_property_type'),
    path('admin-panel/property-type/add/', admin_views.add_property_type, name='add_property_type'),
    path('admin-panel/property-type/<int:id>/edit/', admin_views.edit_property_type, name='edit_property_type'),
    
    path('admin-panel/cities/', admin_views.manage_city, name='manage_city'),
    path('admin-panel/city/add/', admin_views.add_city, name='add_city'),
    path('admin-panel/city/<int:id>/edit/', admin_views.edit_city, name='edit_city'),
    
    path('admin-panel/countries/', admin_views.manage_country, name='manage_country'),
    path('admin-panel/country/add/', admin_views.add_country, name='add_country'),
    path('admin-panel/country/<int:id>/edit/', admin_views.edit_country, name='edit_country'),
    
    path('admin-panel/states/', admin_views.manage_state, name='manage_state'),
    path('admin-panel/state/add/', admin_views.add_state, name='add_state'),
    path('admin-panel/state/<int:id>/edit/', admin_views.edit_state, name='edit_state'),
    
    # Pages
    path('admin-panel/pages/<str:page_type>/', admin_views.page_management, name='page_management'),
    
    # Reports
    path('admin-panel/reports/', admin_views.reports, name='reports'),
    path('admin-panel/reports/details/', admin_views.report_details, name='report_details'),
]
