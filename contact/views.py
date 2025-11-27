from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
import json
import uuid
from .models import Contact, Survey, VirtualReception

def contact_page(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone', '')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        Contact.objects.create(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message
        )
        messages.success(request, "Murojaatingiz muvaffaqiyatli yuborildi!")
        return redirect('contact:contact')
    
    return render(request, 'contact/contact.html', {
        'page_title': 'Elektron qabulxona'
    })

def virtual_reception(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address', '')
        message_type = request.POST.get('message_type')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        attachment = request.FILES.get('attachment')
        
        VirtualReception.objects.create(
            full_name=full_name,
            email=email,
            phone=phone,
            address=address,
            message_type=message_type,
            subject=subject,
            message=message,
            attachment=attachment
        )
        messages.success(request, "Murojaatingiz muvaffaqiyatli yuborildi!")
        return redirect('contact:virtual')
    
    return render(request, 'contact/virtual.html', {
        'page_title': 'Virtual qabulxona'
    })

@csrf_exempt
def survey_submit(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            session_id = request.session.session_key or str(uuid.uuid4())
            
            if not request.session.session_key:
                request.session.create()
            
            survey, created = Survey.objects.get_or_create(
                session_id=session_id,
                defaults={'completed': False}
            )
            
            step = data.get('step')
            answer = data.get('answer')
            
            if step == 1:
                survey.question_1 = answer
            elif step == 2:
                survey.question_2 = answer
            elif step == 3:
                survey.question_3 = answer
            elif step == 4:
                survey.question_4 = answer
            elif step == 5:
                survey.question_5 = answer
            elif step == 6:
                survey.question_6 = answer
            elif step == 7:
                survey.question_7 = answer
            elif step == 8:
                survey.question_8 = answer
                survey.completed = True
            
            survey.save()
            
            return JsonResponse({
                'success': True,
                'step': step,
                'completed': survey.completed
            })
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)}, status=400)
    
    return JsonResponse({'error': 'Invalid request'}, status=400)

def survey_page(request):
    return render(request, 'contact/survey.html', {
        'page_title': "Ochiqlikni ta'minlash bo'yicha so'rovnoma"
    })
