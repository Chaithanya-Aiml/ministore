from django.shortcuts import render, redirect
from .models import Product, Order   # ✅ FIXED import
from django.contrib.auth.decorators import login_required


# 🔐 ORDERS
@login_required
def orders(request):
    user_orders = Order.objects.filter(user=request.user)
    return render(request, 'orders.html', {'orders': user_orders})


# 🏠 HOME + SEARCH
def home(request):
    query = request.GET.get('q')
    
    if query:
        products = Product.objects.filter(name__icontains=query)
    else:
        products = Product.objects.all()

    cart = request.session.get('cart', {})

    return render(request, 'home.html', {
        'products': products,
        'cart_count': sum(cart.values())
    })


# 🛒 ADD TO CART
def add_to_cart(request, id):
    cart = request.session.get('cart', {})

    if isinstance(cart, list):
        cart = {}

    id = str(id)

    if id in cart:
        cart[id] += 1
    else:
        cart[id] = 1

    request.session['cart'] = cart
    return redirect('home')


# ➖ REMOVE FROM CART
def remove_from_cart(request, id):
    cart = request.session.get('cart', {})

    id = str(id)

    if id in cart:
        cart[id] -= 1
        if cart[id] <= 0:
            del cart[id]

    request.session['cart'] = cart
    return redirect('cart')


# 🛒 CART PAGE
def cart(request):
    cart = request.session.get('cart', {})
    items = []
    total_price = 0

    for key, value in cart.items():
        try:
            product = Product.objects.get(id=key)

            subtotal = product.price * value
            total_price += subtotal

            items.append({
                'product': product,
                'quantity': value,
                'subtotal': subtotal
            })
        except:
            pass

    return render(request, 'cart.html', {
        'items': items,
        'total_price': total_price
    })


# 💳 CHECKOUT (FIXED OUTSIDE)
def checkout(request):
    return render(request, 'checkout.html')


# ❤️ WISHLIST PAGE (FIXED INDENTATION)
def wishlist(request):
    wishlist = request.session.get('wishlist', [])
    products = Product.objects.filter(id__in=wishlist)

    return render(request, 'wishlist.html', {'products': products})


# ❤️ ADD TO WISHLIST
def add_to_wishlist(request, id):
    wishlist = request.session.get('wishlist', [])

    if id not in wishlist:
        wishlist.append(id)

    request.session['wishlist'] = wishlist
    return redirect('home')