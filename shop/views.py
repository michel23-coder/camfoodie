from django.shortcuts import render

# Create your views here.


def shop(request, *args, **kwargs):
    """Vue des produits du shop"""
    context = {}

    return render(request, "shop/index.html", context)