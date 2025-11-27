from django.db import models

class Contact(models.Model):
    STATUS_CHOICES = [
        ('new', 'Yangi'),
        ('in_progress', 'Ko\'rib chiqilmoqda'),
        ('resolved', 'Hal qilindi'),
        ('closed', 'Yopildi'),
    ]
    
    name = models.CharField(max_length=200, verbose_name="Ism")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=50, blank=True, verbose_name="Telefon")
    subject = models.CharField(max_length=300, verbose_name="Mavzu")
    message = models.TextField(verbose_name="Xabar")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Holat")
    response = models.TextField(blank=True, verbose_name="Javob")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan")
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Murojaat"
        verbose_name_plural = "Murojaatlar"
    
    def __str__(self):
        return f"{self.name} - {self.subject}"


class SurveyQuestion(models.Model):
    QUESTION_TYPES = [
        ('yes_no', 'Ha/Yo\'q'),
        ('rating', 'Reytingi'),
        ('text', 'Tekst'),
    ]
    
    step = models.IntegerField(verbose_name="Bosqich")
    question = models.TextField(verbose_name="Savol")
    question_type = models.CharField(max_length=20, choices=QUESTION_TYPES, default='yes_no', verbose_name="Savol turi")
    order = models.IntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['step']
        verbose_name = "So'rovnoma savoli"
        verbose_name_plural = "So'rovnoma savollar"
    
    def __str__(self):
        return f"Savol {self.step}: {self.question[:50]}"


class SurveyAnswer(models.Model):
    question = models.ForeignKey(SurveyQuestion, on_delete=models.CASCADE, related_name='answers', verbose_name="Savol")
    answer_text = models.CharField(max_length=200, verbose_name="Javob matni")
    is_correct = models.BooleanField(default=False, verbose_name="To'g'ri javob")
    order = models.IntegerField(default=0, verbose_name="Tartib")
    
    class Meta:
        ordering = ['order']
        verbose_name = "Savol javabi"
        verbose_name_plural = "Savol javablari"
    
    def __str__(self):
        return f"{self.question.step}: {self.answer_text}"


class Survey(models.Model):
    session_id = models.CharField(max_length=100, verbose_name="Sessiya ID")
    question_1 = models.CharField(max_length=10, blank=True, verbose_name="Savol 1")
    question_2 = models.CharField(max_length=10, blank=True, verbose_name="Savol 2")
    question_3 = models.CharField(max_length=10, blank=True, verbose_name="Savol 3")
    question_4 = models.CharField(max_length=10, blank=True, verbose_name="Savol 4")
    question_5 = models.CharField(max_length=10, blank=True, verbose_name="Savol 5")
    question_6 = models.CharField(max_length=10, blank=True, verbose_name="Savol 6")
    question_7 = models.CharField(max_length=10, blank=True, verbose_name="Savol 7")
    question_8 = models.TextField(blank=True, verbose_name="Savol 8 (Izoh)")
    completed = models.BooleanField(default=False, verbose_name="Tugallandi")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan")
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "So'rovnoma"
        verbose_name_plural = "So'rovnomalar"
    
    def __str__(self):
        return f"So'rovnoma - {self.session_id}"


class VirtualReception(models.Model):
    TYPE_CHOICES = [
        ('complaint', 'Shikoyat'),
        ('suggestion', 'Taklif'),
        ('question', 'Savol'),
        ('gratitude', 'Minnatdorchilik'),
    ]
    
    STATUS_CHOICES = [
        ('new', 'Yangi'),
        ('in_progress', 'Ko\'rib chiqilmoqda'),
        ('resolved', 'Hal qilindi'),
    ]
    
    full_name = models.CharField(max_length=200, verbose_name="To'liq ism")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=50, verbose_name="Telefon")
    address = models.TextField(blank=True, verbose_name="Manzil")
    message_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='question', verbose_name="Murojaat turi")
    subject = models.CharField(max_length=300, verbose_name="Mavzu")
    message = models.TextField(verbose_name="Murojaat matni")
    attachment = models.FileField(upload_to='virtual_reception/', blank=True, null=True, verbose_name="Fayl")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Holat")
    response = models.TextField(blank=True, verbose_name="Javob")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan")
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Virtual qabulxona"
        verbose_name_plural = "Virtual qabulxona"
    
    def __str__(self):
        return f"{self.full_name} - {self.subject}"
