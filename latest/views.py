from django.shortcuts import render
from pages.models import Page

def latest(request):
    pages = Page.objects.exclude(slug='')
    return render(request, 'latest/index.html', {
        'current_url': 'latest',
        'pages': pages,
    })
