from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from httpcore import request
from .models import User
from django.contrib.auth.decorators import login_required



def home(request):
    return render(request, 'index.html')

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        role = request.POST['role']
        user = authenticate(request, username=username, password=password)

        if user is not None and user.role == 'user':
            login(request, user)
            return redirect('home')

    return render(request, 'register.html')

def check_username(request):
    username = request.GET.get('username', None)
    data = {
        'exists': User.objects.filter(username=username).exists()
    }
    return JsonResponse(data)

# def login_view(request):
#     if request.method == 'POST':
#         # ... (your existing code to get username/password)
#         username = request.POST['username']
#         password = request.POST['password']
#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             login(request, user)  # <--- THIS LINE IS MANDATORY
#             return redirect('property_list')
  
def login_view(request):
    if request.method == 'POST':
        # ... your existing logic to handle login ...
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('property_list')
        else:
            # Handle invalid login
            return render(request, 'login.html', {'error': 'Invalid credentials'})
            
    # --- THIS IS THE FIX ---
    # You must return something even if it's just a GET request!
    return render(request, 'login.html')

def custom_logout(request):
    logout(request)
    # Redirecting to your home page or login page
    return redirect('login') # This forces the old account to exit
    # ... rest of your login logic


@login_required
def profile_view(request):
    # 'request.user' automatically contains the logged-in user's data
    context = {
        'user': request.user,
    }
    return render(request, 'profile.html', context)
# def user_login(request):
#     if request.method == 'POST':
#         username = request.POST['username']
#         password = request.POST['password']
#         user = authenticate(request, username=username, password=password)

#         if user is not None and user.role == 'user':
#             login(request, user)
#             return redirect('home')

#     return render(request, 'login.html')
