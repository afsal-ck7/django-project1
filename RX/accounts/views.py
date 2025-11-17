from django.shortcuts import redirect, render
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login ,logout

from cart.views import merge_session_cart,_cart_id
from cart.models import CartItem



def register(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        email=request.POST.get('email')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
            
        )
        user.save()
        messages.success(request, "User registered successfully")
        return redirect('accounts:login')
    return render(request, 'register.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

                
        user = authenticate(username=username, password=password)

        if user:
            login(request, user)

            merge_session_cart(request, user)

            response = redirect('cart:cart_detail')
            response.delete_cookie('temp_cart_id')
            return response


        else:
            return render(request, 'login.html', {'error':'Invalid credentials'})

        
    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('shop:allProdCat')


def profile(request):
    
    return render(request, 'profile.html')