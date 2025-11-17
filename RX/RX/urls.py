from django.contrib import admin
from django.urls import path,include
from django.conf.urls.static import static
from  django.conf import settings

urlpatterns = [
    path('accounts/',include('accounts.urls')),
    path('admin/', admin.site.urls),
    path('cart/',include('cart.urls')),
    path('',include ('shop.urls')),
    path('search_apps',include('search_apps.urls')),
    
]

if settings.DEBUG:
    urlpatterns +=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
    urlpatterns +=static(settings.STATIC_URL,document_root=settings.STATIC_ROOT)
    