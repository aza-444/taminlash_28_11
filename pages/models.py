from django.db import models
from django.urls import reverse
from ckeditor_uploader.fields import RichTextUploadingField

class Page(models.Model):
    title = models.CharField(max_length=500, verbose_name="Sarlavha")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    content = RichTextUploadingField(verbose_name="Matn")
    image = models.ImageField(upload_to='pages/', blank=True, null=True, verbose_name="Rasm")
    meta_title = models.CharField(max_length=200, blank=True, verbose_name="Meta sarlavha")
    meta_description = models.TextField(blank=True, verbose_name="Meta tavsif")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    show_in_menu = models.BooleanField(default=False, verbose_name="Menyuda ko'rsatish")
    order = models.IntegerField(default=0, verbose_name="Tartib")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan")
    
    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = "Sahifa"
        verbose_name_plural = "Sahifalar"
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('pages:detail', kwargs={'slug': self.slug})


class Tender(models.Model):
    STATUS_CHOICES = [
        ('active', 'Faol'),
        ('completed', 'Tugallangan'),
        ('cancelled', 'Bekor qilingan'),
    ]
    
    title = models.CharField(max_length=500, verbose_name="Sarlavha")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    description = RichTextUploadingField(verbose_name="Tavsif")
    deadline = models.DateField(verbose_name="Muddat")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active', verbose_name="Holat")
    attachment = models.FileField(upload_to='tenders/', blank=True, null=True, verbose_name="Fayl")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan")
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Tender"
        verbose_name_plural = "Tenderlar"
    
    def __str__(self):
        return self.title


class Vacancy(models.Model):
    title = models.CharField(max_length=500, verbose_name="Lavozim")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    department = models.CharField(max_length=200, verbose_name="Bo'lim")
    description = RichTextUploadingField(verbose_name="Tavsif")
    requirements = RichTextUploadingField(verbose_name="Talablar")
    salary = models.CharField(max_length=100, blank=True, verbose_name="Maosh")
    deadline = models.DateField(blank=True, null=True, verbose_name="Muddat")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan")
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Vakansiya"
        verbose_name_plural = "Vakansiyalar"
    
    def __str__(self):
        return self.title
