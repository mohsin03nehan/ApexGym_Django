from django.shortcuts import render

def home(request):
    content = {
        'title': 'Apex Gym',
    }
    return render(request, 'index.html', content)

def product(request):
    return render(request, 'product.html')

def cart(request):
    return render(request, 'cart.html')

def checkout(request):
    return render(request, 'checkout.html')

