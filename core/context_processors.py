from .models import SiteSettings, QuickLink, Partner, TrustStatistics

def site_settings(request):
    try:
        settings = SiteSettings.objects.first()
    except:
        settings = None
    
    try:
        quick_links = QuickLink.objects.filter(is_active=True)
    except:
        quick_links = []
    
    try:
        partners = Partner.objects.filter(is_active=True)
    except:
        partners = []
    
    try:
        trust_stats = TrustStatistics.objects.first()
    except:
        trust_stats = None
    
    return {
        'site_settings': settings,
        'quick_links': quick_links,
        'partners': partners,
        'trust_stats': trust_stats,
    }
