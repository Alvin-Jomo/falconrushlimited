# core/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages

from .models import CompanyInfo, Service, Route
from .forms import CustomUserCreationForm


def homepage(request):
    company_info = CompanyInfo.objects.first()
    services = Service.objects.all()

    # Get routes categorized by region
    western_routes = Route.objects.filter(region='western')
    coastal_routes = Route.objects.filter(region='coastal')

    context = {
        'company': company_info,
        'services': services,
        'western_routes': western_routes,
        'coastal_routes': coastal_routes,
    }
    return render(request, 'core/homepage.html', context)


def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()  # Save user
            messages.success(request, '🎉 Registration successful! Please log in.')
            return redirect('login')  # ✅ redirect to login page
        else:
            messages.error(request, '⚠️ Please correct the errors below.')
    else:
        form = CustomUserCreationForm()

    return render(request, 'core/register.html', {'form': form})
