from django.db import models
from django.urls import reverse
from ckeditor_uploader.fields import RichTextUploadingField

class Station(models.Model):
    STATION_TYPES = [
        ('ies', 'IES - Issiqlik Elektr Stansiya'),
        ('iem', 'IEM - Issiqlik Elektr Markazi'),
    ]
    
    name = models.CharField(max_length=300, verbose_name="Nomi")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    station_type = models.CharField(max_length=10, choices=STATION_TYPES, default='ies', verbose_name="Turi")
    description = RichTextUploadingField(verbose_name="Tavsif")
    short_description = models.TextField(blank=True, verbose_name="Qisqa tavsif")
    image = models.ImageField(upload_to='stations/', verbose_name="Rasm")
    
    latitude = models.DecimalField(max_digits=10, decimal_places=7, verbose_name="Kenglik")
    longitude = models.DecimalField(max_digits=10, decimal_places=7, verbose_name="Uzunlik")
    
    installed_capacity = models.CharField(max_length=100, verbose_name="O'rnatilgan quvvat (MVt)")
    actual_capacity = models.CharField(max_length=100, verbose_name="Amaldagi quvvat (MVt)")
    electricity_produced = models.CharField(max_length=100, blank=True, verbose_name="Elektr ishlab chiqarish")
    heat_produced = models.CharField(max_length=100, blank=True, verbose_name="Issiqlik ishlab chiqarish")
    employees = models.IntegerField(default=0, verbose_name="Xodimlar soni")
    founded_year = models.IntegerField(default=1960, verbose_name="Tashkil etilgan yil")
    
    address = models.TextField(blank=True, verbose_name="Manzil")
    phone = models.CharField(max_length=50, blank=True, verbose_name="Telefon")
    email = models.EmailField(blank=True, verbose_name="Email")
    website = models.URLField(blank=True, verbose_name="Veb-sayt")
    
    order = models.IntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Stansiya"
        verbose_name_plural = "Stansiyalar"
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('stations:detail', kwargs={'slug': self.slug})


class StationGallery(models.Model):
    station = models.ForeignKey(Station, on_delete=models.CASCADE, related_name='gallery', verbose_name="Stansiya")
    image = models.ImageField(upload_to='stations/gallery/', verbose_name="Rasm")
    caption = models.CharField(max_length=200, blank=True, verbose_name="Sarlavha")
    order = models.IntegerField(default=0, verbose_name="Tartib")
    
    class Meta:
        ordering = ['order']
        verbose_name = "Galereya rasmi"
        verbose_name_plural = "Galereya rasmlari"
    
    def __str__(self):
        return f"{self.station.name} - {self.caption or 'Rasm'}"
