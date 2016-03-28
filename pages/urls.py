from django.conf.urls import url
from .views import *

urlpatterns = [
    url(r'^$', page, name="homepage"),
    url(r'^([^/]+)/$', page, name='page'),
]
