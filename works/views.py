from django.shortcuts import render, get_object_or_404
from .models import *
from pages.models import Page

def works_index(request):
    pages = Page.objects.exclude(slug='')
    categories = Category.objects.all()
    if not request.user.is_staff:
        categories = [c for c in categories if c.works.all()]
    return render(request, 'works/index.html', {
        'current_url': 'works',
        'pages': pages,
        'categories': categories,
    })

def category(request, name):
    pages = Page.objects.exclude(slug='')
    category = get_object_or_404(Category, name=name)
    return render(request, 'works/category.html', {
        'current_url': 'works',
        'pages': pages,
        'category': category,
        'works': category.works.all(),
    })

def work(request, order):
    pages = Page.objects.exclude(slug='')
    work = get_object_or_404(Work, order=order)
    return render(request, 'works/work.html', {
        'current_url': 'works',
        'pages': pages,
        'work': work,
    })
