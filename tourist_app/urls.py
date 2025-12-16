from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from tourist_app.views import (
    DestinationViewSet,
    DestinationImageViewSet,
    destination_spa,
    destination_detail,
)
from django.conf import settings
from django.conf.urls.static import static

router = DefaultRouter()
router.register(r'destinations', DestinationViewSet)
router.register(r'images', DestinationImageViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),

    # Single-page CRUD UI
    path('', destination_spa, name='destination_spa'),

    # Optional detail page (if you still need it)
    path('destination/<int:pk>/', destination_detail, name='destination_detail'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

