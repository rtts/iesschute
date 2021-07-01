from django.conf import settings
from django.urls import path, include
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
import works.urls, pages.urls, latest.urls, contact.urls, projects.urls

urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('admin/', admin.site.urls),
    path('works/', include(works.urls)),
    path('projects/', include(projects.urls)),
    path('news/', include(latest.urls)),
    path('contact/', include(contact.urls)),
    path('', include(pages.urls)),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


admin.site.site_header = 'Beheerdersinterface'
admin.site.site_title = 'Beheerdersinterface'
admin.site.site_url = None
admin.site.index_title = 'Overzicht'
