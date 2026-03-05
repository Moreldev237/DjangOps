# djangops/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls',)),
    path('comptes/', include('accounts.urls')),
    path('formations/', include(('courses.urls', 'courses'), namespace='courses')),
    path('quiz/', include('quiz.urls')),
    path('support/', include('support.urls')),
    
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)