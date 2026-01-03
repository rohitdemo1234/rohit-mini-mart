from django.shortcuts import render , redirect
from django.http import HttpResponse
from store.models import Product
from django.contrib.auth.models import User
from django.contrib.auth import authenticate ,login,logout
from django.contrib.auth.decorators import login_required
# Create your views here.
@login_required(login_url='login')
def home(request):
    products=Product.objects.all()
    return render(request,'store/home.html',{"products":products})
def signup_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = User.objects.create_user(username=username, password=password)
        user.save()

        return redirect('login')

    return render(request, 'store/signup.html')
def login_view(request):
    error = None

    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            error = "Invalid username or password"

    return render(request, 'store/login.html', {'error': error})



def logout_view(request):
    logout(request)
    return redirect('login')

from django.shortcuts import render, redirect
from .models import Product

from django.shortcuts import render, redirect
from .models import Product

# ADD TO CART
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})

    pid = str(product_id)

    if pid in cart:
        cart[pid] += 1
    else:
        cart[pid] = 1

    request.session['cart'] = cart
    return redirect('view_cart')


# VIEW CART
def view_cart(request):
    cart = request.session.get('cart', {})
    product_ids = cart.keys()

    products = Product.objects.filter(id__in=product_ids)

    cart_items = []
    for product in products:
        cart_items.append({
            'product': product,
            'qty': cart[str(product.id)]
        })

    return render(request, 'store/cart.html', {'cart_items': cart_items})


# PLUS
def plus_cart(request, product_id):
    cart = request.session.get('cart', {})
    pid = str(product_id)

    cart[pid] += 1

    request.session['cart'] = cart
    return redirect('view_cart')


# MINUS
def minus_cart(request, product_id):
    cart = request.session.get('cart', {})
    pid = str(product_id)

    if cart[pid] > 1:
        cart[pid] -= 1
    else:
        del cart[pid]

    request.session['cart'] = cart
    return redirect('view_cart')


# REMOVE
def remove_cart(request, product_id):
    cart = request.session.get('cart', {})
    pid = str(product_id)

    if pid in cart:
        del cart[pid]

    request.session['cart'] = cart
    return redirect('view_cart')
