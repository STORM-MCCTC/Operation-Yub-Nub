from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required

def landing_page(request):
    return render(request, 'cafeteria/landing.html')

def login_page(request):
    error = None

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('secret_menu')
        else:
            error = "Invalid username or password"

    return render(request, 'cafeteria/login.html', {"error": error})

@login_required(login_url='login')
def secret_menu(request):
    return render(request, 'cafeteria/secret_menu.html')