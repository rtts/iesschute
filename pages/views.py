from django.shortcuts import render, get_object_or_404
from .models import *

def page(request, slug=''):
    page = get_object_or_404(Page, slug=slug)
    pages = Page.objects.exclude(slug='')
    return render(request, 'pages/page.html', {
        'page': page,
        'pages': pages,
    })
