from django.conf.urls import url
from .views import *

urlpatterns = [
    url(r'^$', contact, name="contact"),
    url(r'^bedankt/$', bedankt, name="bedankt"),
]
