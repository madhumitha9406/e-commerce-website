from django.shortcuts import render


def index(request):
    return render(request, 'store/index.html')


def products(request):
    return render(request, 'store/products.html')


def product_detail(request, product_id):
    return render(request, 'store/product_detail.html', {'product_id': product_id})


def cart(request):
    return render(request, 'store/cart.html')


def checkout(request):
    return render(request, 'store/checkout.html')


def orders(request):
    return render(request, 'store/orders.html')


def profile(request):
    return render(request, 'store/profile.html')
