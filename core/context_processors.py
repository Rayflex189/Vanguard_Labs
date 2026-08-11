from datetime import datetime
from .models import SiteSettings, CompanyStats

def site_settings(request):
    try:
        settings_obj = SiteSettings.objects.first()
    except Exception:
        settings_obj = None
        
    try:
        stats_list = CompanyStats.objects.all()
    except Exception:
        stats_list = []

    return {
        'site_settings': settings_obj,
        'company_stats': stats_list,
        'current_year': datetime.now().year,
    }
