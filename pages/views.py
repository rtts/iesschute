from django.shortcuts import render, get_object_or_404
from .models import *

def page(request, slug=''):
    page = get_object_or_404(Page, slug=slug)
    pages = Page.objects.exclude(slug='')
    return render(request, 'pages/page.html', {
        'current_url': request.resolver_match.url_name,
        'page': page,
        'pages': pages,
    })
