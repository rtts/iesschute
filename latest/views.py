from django.shortcuts import render
from pages.models import Page
from .models import *

def latest(request):
    pages = Page.objects.exclude(slug='')
    messages = Message.objects.all()
    return render(request, 'latest/index.html', {
        'current_url': 'latest',
        'pages': pages,
        'messages': messages,
    })
