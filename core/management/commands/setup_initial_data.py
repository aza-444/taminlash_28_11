from django.core.management.base import BaseCommand
from core.models import SiteSettings, Slider, QuickLink, Statistics, Partner, TrustStatistics
from stations.models import Station
from pages.models import Page
from news.models import Category, News

class Command(BaseCommand):
    help = 'Boshlang\'ich ma\'lumotlarni yuklash'

    def handle(self, *args, **options):
        SiteSettings.objects.get_or_create(
            id=1,
            defaults={
                'site_name': 'Issiqlik elektr stansiyalari',
                'site_description': "O'zbekiston Respublikasi Issiqlik Elektr Stansiyalari Aksiyadorlik Jamiyati",
                'phone': '+998 71 200 00 00',
                'email': 'info@tpp.uz',
                'address': '100000, Toshkent shahri, Navoiy ko\'chasi, 1-uy',
                'telegram': 'https://t.me/issiqlik_elektr',
            }
        )
        self.stdout.write(self.style.SUCCESS('Sayt sozlamalari yaratildi'))

        TrustStatistics.objects.get_or_create(
            id=1,
            defaults={
                'total_calls': 400,
                'rating_5': 185,
                'rating_4': 66,
                'rating_3': 45,
                'rating_2': 33,
                'rating_1': 71,
            }
        )
        self.stdout.write(self.style.SUCCESS('Ishonch statistikasi yaratildi'))

        stations_data = [
            {'name': 'Toshkent IES', 'slug': 'toshkent-ies', 'station_type': 'ies', 'lat': 41.2995, 'lng': 69.2401, 'installed': '1860 MVt', 'actual': '1750 MVt', 'year': 1963},
            {'name': 'Sirdaryo IES', 'slug': 'sirdaryo-ies', 'station_type': 'ies', 'lat': 40.8389, 'lng': 68.6653, 'installed': '3000 MVt', 'actual': '2800 MVt', 'year': 1972},
            {'name': 'Navoiy IES', 'slug': 'navoiy-ies', 'station_type': 'ies', 'lat': 40.0844, 'lng': 65.3792, 'installed': '1250 MVt', 'actual': '1100 MVt', 'year': 1964},
            {'name': 'Yangi-Angren IES', 'slug': 'yangi-angren-ies', 'station_type': 'ies', 'lat': 41.0167, 'lng': 70.1500, 'installed': '150 MVt', 'actual': '130 MVt', 'year': 2012},
            {'name': 'Tolimarjon IES', 'slug': 'tolimarjon-ies', 'station_type': 'ies', 'lat': 39.1167, 'lng': 65.2833, 'installed': '900 MVt', 'actual': '850 MVt', 'year': 2016},
            {'name': 'Toshkent IEM', 'slug': 'toshkent-iem', 'station_type': 'iem', 'lat': 41.3111, 'lng': 69.2797, 'installed': '540 MVt', 'actual': '500 MVt', 'year': 1958},
            {'name': "Farg'ona IEM", 'slug': 'fargona-iem', 'station_type': 'iem', 'lat': 40.3842, 'lng': 71.7878, 'installed': '300 MVt', 'actual': '270 MVt', 'year': 1962},
            {'name': 'Samarqand IEM', 'slug': 'samarqand-iem', 'station_type': 'iem', 'lat': 39.6547, 'lng': 66.9597, 'installed': '200 MVt', 'actual': '180 MVt', 'year': 1960},
        ]

        for i, s in enumerate(stations_data):
            Station.objects.get_or_create(
                slug=s['slug'],
                defaults={
                    'name': s['name'],
                    'station_type': s['station_type'],
                    'latitude': s['lat'],
                    'longitude': s['lng'],
                    'installed_capacity': s['installed'],
                    'actual_capacity': s['actual'],
                    'founded_year': s['year'],
                    'short_description': f"{s['name']} - O'zbekiston energetika tizimining muhim bo'lagi",
                    'description': f"<p>{s['name']} O'zbekiston Respublikasi energetika tizimining eng muhim stansiyalaridan biri hisoblanadi.</p>",
                    'employees': 500 + i * 100,
                    'order': i,
                    'image': '',
                }
            )
        self.stdout.write(self.style.SUCCESS('Stansiyalar yaratildi'))

        pages_data = [
            {'title': 'Bugungi IES', 'slug': 'today-ies'},
            {'title': 'Tarix', 'slug': 'tarix'},
            {'title': 'Rahbariyat', 'slug': 'rahbariyat'},
            {'title': 'Tuzilma', 'slug': 'tuzilma'},
            {'title': 'Strategiya', 'slug': 'strategiya'},
            {'title': 'Loyihalar', 'slug': 'loyihalar'},
            {'title': 'Investitsiyalar', 'slug': 'investitsiyalar'},
            {'title': "Ochiq ma'lumotlar", 'slug': 'ochiq-malumotlar'},
            {'title': 'Korrupsiyaga qarshi', 'slug': 'korrupsiyaga-qarshi'},
            {'title': 'Kasaba uyushmasi', 'slug': 'kasaba-uyushmasi'},
            {'title': "Axborot so'rash tartibi", 'slug': 'axborot-sorash'},
        ]

        for p in pages_data:
            Page.objects.get_or_create(
                slug=p['slug'],
                defaults={
                    'title': p['title'],
                    'content': f"<h2>{p['title']}</h2><p>Bu sahifa haqida ma'lumot tez orada qo'shiladi.</p>",
                }
            )
        self.stdout.write(self.style.SUCCESS('Sahifalar yaratildi'))

        self.stdout.write(self.style.SUCCESS('Barcha boshlang\'ich ma\'lumotlar muvaffaqiyatli yuklandi!'))
