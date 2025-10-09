from django.contrib import admin
from django.urls import path, include
from core import views as core_views
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.generic import TemplateView, RedirectView
from django.conf import settings
from django.conf.urls.static import static

# Custom error handlers (these reference views in core.views)
handler404 = 'core.views.handler404'
handler500 = 'core.views.handler500'
handler403 = 'core.views.handler403'

urlpatterns = [
    # Django Admin
    path('admin/', admin.site.urls),
    
    # REST API
    path('api/', include('core.api_urls')),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
    
    # Social Auth
    path('social-auth/', include('social_django.urls', namespace='social')),
    
    # Core application URLs
    path('', include('core.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)









