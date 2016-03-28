from django.conf.urls import url
from .views import *

urlpatterns = [
    url(r'^$', works_index, name="works_index"),
]
