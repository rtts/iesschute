from django.conf import settings
from django.conf.urls import url, include
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth.views import login, logout
import works.urls, pages.urls, latest.urls, contact.urls, projects.urls

urlpatterns = [
    url(r'^login/$', login, name='login'),
    url(r'^logout/$', logout, name='logout'),
    url(r'^admin/', include(admin.site.urls)),
    url(r'^works/', include(works.urls)),
    url(r'^projects/', include(projects.urls)),
    url(r'^news/', include(latest.urls)),
    url(r'^contact/', include(contact.urls)),
    url(r'^', include(pages.urls)),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


admin.site.site_header = 'Beheerdersinterface'
admin.site.site_title = 'Beheerdersinterface'
admin.site.site_url = None
admin.site.index_title = 'Overzicht'
