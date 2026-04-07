from .models import Admin, UserProfile

def rems_context(request):
    context = {}
    
    # Admin context
    aid = request.session.get('remsaid')
    if aid:
        context['admin_info'] = Admin.objects.filter(id=aid).first()
        
    # User context
    uid = request.session.get('remsuid')
    if uid:
        context['user_info'] = UserProfile.objects.filter(id=uid).first()
        
    return context
