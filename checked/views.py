import random
import string
from django.shortcuts import render
from django.http import HttpResponse
from .models import form as FormModel  

def danger(request):
    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        user_captcha = request.POST.get('captcha')

        real_captcha = request.session.get('captcha_answer')

        if not user_captcha or user_captcha.upper() != real_captcha:
            return HttpResponse("❌ Wrong Captcha")

        obj = FormModel(
            Name=name,
            Age=age,
            Gender=gender,
            Captcha=user_captcha
        )
        obj.save()

        return HttpResponse("✅ Form Submitted Successfully")

    captcha_text = ''.join(
        random.choices(string.ascii_uppercase + string.digits, k=6)  
    )
    request.session['captcha_answer'] = captcha_text

    return render(request, 'index.html', {'captcha': captcha_text})
