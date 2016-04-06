from django.shortcuts import render, get_object_or_404
from pages.models import Page

def contact(request):
    pages = Page.objects.exclude(slug='')
    return render(request, 'contact/contact.html', {
        'current_url': request.resolver_match.url_name,
        'pages': pages,
    })
