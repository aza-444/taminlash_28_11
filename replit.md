# TPP.UZ Clone - O'zbekiston Issiqlik Elektr Stansiyalari

## Loyiha haqida
Bu loyiha O'zbekiston Issiqlik Elektr Stansiyalari (TPP.UZ) rasmiy veb-saytining to'liq klonidir. Django framework asosida yaratilgan.

## Texnologiyalar
- **Backend**: Python 3.11, Django 5.x
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Kutubxonalar**: 
  - Leaflet.js (interaktiv xarita)
  - Font Awesome 6 (ikonkalar)
  - AOS (animatsiyalar)
- **Ma'lumotlar bazasi**: SQLite (development), PostgreSQL (production)
- **Rasmlar servisi**: Pillow

## Loyiha tuzilmasi
```
tpp_clone/
├── tpp_project/         # Django sozlamalari
│   ├── settings.py      # Asosiy sozlamalar
│   ├── urls.py          # Bosh URL routeri
│   └── wsgi.py          # WSGI konfiguratsiya
├── core/                # Asosiy app (bosh sahifa, sozlamalar)
│   ├── models.py        # SiteSettings, Slider, Statistics
│   ├── views.py         # home, search
│   └── templates/
├── news/                # Yangiliklar va videolar
│   ├── models.py        # Category, News, Video
│   └── views.py         # news_list, news_detail, videos
├── pages/               # Statik sahifalar
│   ├── models.py        # Page, Tender, Vacancy
│   └── views.py         # page_detail
├── stations/            # Elektr stansiyalari
│   ├── models.py        # Station
│   └── views.py         # station_list, station_detail
├── contact/             # Aloqa va so'rovnoma
│   ├── models.py        # Contact, Survey, VirtualReception
│   └── views.py         # contact, survey
├── templates/           # Shablonlar
│   ├── base.html        # Asosiy shablon
│   └── core/home.html   # Bosh sahifa
└── static/              # Statik fayllar
    ├── css/style.css    # Asosiy uslublar
    ├── js/main.js       # JavaScript
    └── images/          # Rasmlar
```

## Asosiy xususiyatlar
1. **Karusel slayder** - Hero bo'limida avtomatik aylanuvchi slayder
2. **Interaktiv xarita** - Leaflet.js bilan O'zbekiston xaritasi
3. **So'rovnoma tizimi** - 8 bosqichli foydalanuvchi fikr-mulohazalari
4. **Dark mode** - Qorong'i va yorug' rejim almashtirish
5. **Ko'p tilli qo'llab-quvvatlash** - O'zbek, Rus, Ingliz tillari
6. **SEO optimizatsiya** - Meta teglar, Open Graph
7. **Responsive dizayn** - Mobil va desktop uchun moslashgan

## Ishga tushirish
```bash
# Django serverni ishga tushirish
python manage.py runserver 0.0.0.0:5000
```

## Admin panel
- URL: `/admin/`
- Foydalanuvchi: `admin`
- Parol: `admin123` (development uchun)

## Muhim eslatmalar
- CKEditor 4 security ogohlantirish bor - kelajakda CKEditor 5 ga o'tish tavsiya etiladi
- Static fayllar WhiteNoise orqali xizmat ko'rsatiladi
- Production uchun gunicorn ishlatiladi

## So'nggi o'zgarishlar
- 2025-11-27: Loyiha yaratildi, barcha asosiy funksiyalar qo'shildi
- Bosh sahifa to'liq yaratildi
- 8 ta issiqlik elektr stansiyasi ma'lumotlari qo'shildi
- Interaktiv O'zbekiston xaritasi integratsiya qilindi
- Dark mode va animatsiyalar qo'shildi

## Foydalanuvchi sozlamalari
- Til: O'zbek (asosiy)
- Dark mode: Yoqilgan/O'chirilgan holda saqlanadi
