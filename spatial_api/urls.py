from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import PointItemViewSet, PolygonItemViewSet

router = DefaultRouter()
router.register(r'points', PointItemViewSet)
router.register(r'polygons', PolygonItemViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]
