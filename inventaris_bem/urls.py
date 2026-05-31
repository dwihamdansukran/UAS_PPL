"""
URL configuration for inventaris_bem project.
"""

from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # ---- Intercept Admin Login ----
    path('admin/login/', auth_views.LoginView.as_view(template_name='registration/login.html', redirect_authenticated_user=True)),
    
    path('admin/', admin.site.urls),
    path('', include('inventory.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
