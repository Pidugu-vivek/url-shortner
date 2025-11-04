import random
import string
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login as auth_login
from .models import URL
from django.http import HttpResponseRedirect


def generate_unique_code(length=6):
    charset = string.ascii_letters + string.digits
    while True:
        code = ''.join(random.choices(charset, k=length))
        if not URL.objects.filter(short_code=code).exists():
            return code


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})


@login_required
def home(request):
    if request.method == 'POST':
        long_url = request.POST.get('long_url')
        if long_url:
            code = generate_unique_code(6)
            url_obj = URL.objects.create(user=request.user, long_url=long_url, short_code=code)
            short_link = request.build_absolute_uri(f'/{url_obj.short_code}/')
            return render(request, 'success.html', {'short_link': short_link})
    return render(request, 'home.html')


@login_required
def dashboard(request):
    urls = URL.objects.filter(user=request.user).order_by('-id')
    return render(request, 'dashboard.html', {'urls': urls})


def redirect_short_code(request, short_code):
    url_obj = get_object_or_404(URL, short_code=short_code)
    return HttpResponseRedirect(url_obj.long_url)
