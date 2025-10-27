from django.shortcuts import render
import string
import random


def home(request):
    return render(request, 'home.html')


def password(request):
    pool = string.ascii_letters
    length = int(request.POST['length'])
    numbersOn = request.POST.get('numbers')
    pool += string.digits if numbersOn else ''
    specialsOn = request.POST.get('numbers')
    pool += string.punctuation if specialsOn else ''

    user_password = ''
    for _ in range(length):
        user_password += random.choice(pool)
    return render(request, 'password.html', {'password': user_password, 'length': length})
