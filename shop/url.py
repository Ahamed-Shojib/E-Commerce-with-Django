from django.conf.urls.static import static
from django.urls import path

from django_1 import settings
from . import views

urlpatterns = [
    path("", views.homepage, name='homepage'),
    path("product/", views.NewProducts, name='new_products')
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

