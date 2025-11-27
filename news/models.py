from django.db import models
from django.urls import reverse
from ckeditor_uploader.fields import RichTextUploadingField

class Category(models.Model):
    name = models.CharField(max_length=200, verbose_name="Kategoriya nomi")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    order = models.IntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    
    class Meta:
        ordering = ['order']
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('news:category', kwargs={'slug': self.slug})


class News(models.Model):
    title = models.CharField(max_length=500, verbose_name="Sarlavha")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    excerpt = models.TextField(blank=True, verbose_name="Qisqacha")
    content = RichTextUploadingField(verbose_name="Matn")
    image = models.ImageField(upload_to='news/', verbose_name="Rasm")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Kategoriya")
    views = models.IntegerField(default=0, verbose_name="Ko'rishlar")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    is_featured = models.BooleanField(default=False, verbose_name="Tanlangan")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan")
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Yangilik"
        verbose_name_plural = "Yangiliklar"
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('news:detail', kwargs={'slug': self.slug})


class Video(models.Model):
    title = models.CharField(max_length=500, verbose_name="Sarlavha")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    description = models.TextField(blank=True, verbose_name="Tavsif")
    thumbnail = models.ImageField(upload_to='videos/', verbose_name="Eskiz rasm")
    video_url = models.URLField(verbose_name="Video havolasi (YouTube)")
    views = models.IntegerField(default=0, verbose_name="Ko'rishlar")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan")
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Video"
        verbose_name_plural = "Videolar"
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('news:video_detail', kwargs={'slug': self.slug})
    
    def get_embed_url(self):
        if 'youtube.com/watch?v=' in self.video_url:
            video_id = self.video_url.split('v=')[1].split('&')[0]
            return f'https://www.youtube.com/embed/{video_id}'
        elif 'youtu.be/' in self.video_url:
            video_id = self.video_url.split('youtu.be/')[1].split('?')[0]
            return f'https://www.youtube.com/embed/{video_id}'
        return self.video_url


class DailyData(models.Model):
    date = models.DateField(verbose_name="Sana")
    electricity_produced = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Ishlab chiqarilgan elektr (kVt.s)")
    heat_produced = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Ishlab chiqarilgan issiqlik (Gkal)")
    gas_consumed = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Sarflangan gaz (ming m³)")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date']
        verbose_name = "Kunlik ma'lumot"
        verbose_name_plural = "Kunlik ma'lumotlar"
    
    def __str__(self):
        return f"{self.date} - {self.electricity_produced} kVt.s"
