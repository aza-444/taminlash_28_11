from django.db import models

class SiteSettings(models.Model):
    site_name = models.CharField(max_length=200, default="Issiqlik elektr stansiyalari")
    site_description = models.TextField(blank=True)
    logo = models.ImageField(upload_to='site/', blank=True, null=True)
    favicon = models.ImageField(upload_to='site/', blank=True, null=True)
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    facebook = models.URLField(blank=True)
    telegram = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    youtube = models.URLField(blank=True)
    
    class Meta:
        verbose_name = "Sayt sozlamalari"
        verbose_name_plural = "Sayt sozlamalari"
    
    def __str__(self):
        return self.site_name


class Slider(models.Model):
    title = models.CharField(max_length=300, verbose_name="Sarlavha")
    image = models.ImageField(upload_to='slides/', verbose_name="Rasm")
    link = models.URLField(blank=True, verbose_name="Havola")
    order = models.IntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Slayder"
        verbose_name_plural = "Slayderlar"
    
    def __str__(self):
        return self.title


class QuickLink(models.Model):
    title = models.CharField(max_length=200, verbose_name="Sarlavha")
    icon = models.ImageField(upload_to='icons/', verbose_name="Ikonka")
    link = models.CharField(max_length=500, verbose_name="Havola")
    order = models.IntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    
    class Meta:
        ordering = ['order']
        verbose_name = "Tezkor havola"
        verbose_name_plural = "Tezkor havolalar"
    
    def __str__(self):
        return self.title


class Statistics(models.Model):
    title = models.CharField(max_length=200, verbose_name="Sarlavha")
    value = models.CharField(max_length=100, verbose_name="Qiymat")
    unit = models.CharField(max_length=50, verbose_name="Birlik")
    icon = models.ImageField(upload_to='icons/', blank=True, null=True, verbose_name="Ikonka")
    order = models.IntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    
    class Meta:
        ordering = ['order']
        verbose_name = "Statistika"
        verbose_name_plural = "Statistikalar"
    
    def __str__(self):
        return f"{self.title}: {self.value} {self.unit}"


class Partner(models.Model):
    name = models.CharField(max_length=200, verbose_name="Nomi")
    logo = models.ImageField(upload_to='partners/', verbose_name="Logo")
    link = models.URLField(verbose_name="Havola")
    order = models.IntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    
    class Meta:
        ordering = ['order']
        verbose_name = "Hamkor"
        verbose_name_plural = "Hamkorlar"
    
    def __str__(self):
        return self.name


class TrustStatistics(models.Model):
    total_calls = models.IntegerField(default=0, verbose_name="Qo'ng'iroqlar soni")
    rating_5 = models.IntegerField(default=0, verbose_name="5 ball")
    rating_4 = models.IntegerField(default=0, verbose_name="4 ball")
    rating_3 = models.IntegerField(default=0, verbose_name="3 ball")
    rating_2 = models.IntegerField(default=0, verbose_name="2 ball")
    rating_1 = models.IntegerField(default=0, verbose_name="1 ball")
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Ishonch telefoni statistikasi"
        verbose_name_plural = "Ishonch telefoni statistikasi"
    
    def __str__(self):
        return f"Statistika: {self.total_calls} qo'ng'iroq"
