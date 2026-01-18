from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, get_user_model, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.views.decorators.cache import never_cache


@never_cache
def login_page(request):
    if 'next' in request.GET:
        return redirect('login')

    # If user is already logged in → redirect to dashboard
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)                   # create session
            request.session['logged_in'] = True    # optional extra session flag
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'home/login.html')

User = get_user_model()

def signup_page(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        address = request.POST.get("address")
        rollNo = request.POST.get("rollNo")
        password = request.POST.get("password")
        role = "student"     # 🔥 SET A DEFAULT ROLE

        User.objects.create_user(
            username=email,
            email=email,
            password=password,
            name=name,
            mobile=mobile,
            address=address,
            rollNo=rollNo,
            role=role      # <-- FIX
        )

        return redirect("/login/")
    return render(request, "home/signup.html")

@never_cache
@login_required(login_url='login')
def dashboard(request):
    return render(request, 'home/dashboard.html')

def logout_page(request):
    logout(request)          # logs out user
    request.session.flush()  # clears all session data
    return redirect('login')