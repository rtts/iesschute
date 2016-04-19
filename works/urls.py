from django.conf.urls import url
from .views import *

urlpatterns = [
    url(r'^$', works_index, name='works_index'),
    url(r'^([^/]+)/$', category, name='category'),
    url(r'^([^/]+)/([0-9]+)/$', work, name='work'),
]
