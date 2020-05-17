from django.shortcuts import render, get_object_or_404
from django.core.mail import EmailMessage
from django.http import HttpResponseRedirect, HttpResponseBadRequest
from pages.models import Page

def contact(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        body = request.POST.get('body')
        body = '''
Afzender: {}

{}
'''.format(email, body)
        if email and body:
            email = EmailMessage(
                subject='Ingevuld contactformulier op iesschute.nl',
                to=['ies@iesschute.nl'],
                body=body,
                headers = {'Reply-To': email},
            )
            email.send()
            return HttpResponseRedirect('/contact/bedankt/')
        else:
            return HttpResponseBadRequest('U heeft geen afzender en/of bericht ingevuld!')

    pages = Page.objects.exclude(slug='')
    contactpage = Page.objects.get(slug='contact')
    return render(request, 'contact/contact.html', {
        'contactpage': contactpage,
        'current_url': request.resolver_match.url_name,
        'pages': pages,
    })

def bedankt(request):
    pages = Page.objects.exclude(slug='')
    return render(request, 'contact/bedankt.html', {
        'pages': pages,
    })
