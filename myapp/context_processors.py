# myapp/context_processors.py
from .models import SiteSettings
def global_menu(request):
    """
    Return menu items from backend. Template will loop over this list.
    You can later replace this with DB queries or settings.
    """
    menu_items = [
        {'title': 'Home', 'url': '/'},
        {'title': 'About Us', 'url': '/about/'},
        {'title': 'Product Categories', 'url': '/products/'},
    ]
    # You can also provide brand text and tagline from backend here
    brand = {
        'large': 'CGM',
        'title': 'Cygma General Marketing',
        'tagline': 'Global Reach, Local Expertise',
    }
    return {
        'NAV_MENU': menu_items,
        'BRAND': brand,
        'ENQUIRY_URL': '/enquiry/',  # used by the blue button
    }



def site_settings(request):
    settings = SiteSettings.objects.first()
    return {'site_settings': settings}

