from django.conf.urls import url
from .views import *

urlpatterns = [
    url(r'^$', projects_index, name='projects_index'),
    url(r'^([^/]+)/$', project, name='project'),
]
