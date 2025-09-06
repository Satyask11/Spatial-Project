from django.contrib import admin
from django.conf import settings
USE_SPATIAL = getattr(settings, 'USE_SPATIAL', True)
if USE_SPATIAL:
    from django.contrib.gis.admin import OSMGeoAdmin
from .models import PointItem, PolygonItem

if USE_SPATIAL:
    @admin.register(PointItem)
    class PointAdmin(OSMGeoAdmin):
        list_display = ('id', 'name', 'location', 'created_at')

    @admin.register(PolygonItem)
    class PolygonAdmin(OSMGeoAdmin):
        list_display = ('id', 'name', 'created_at')
else:
    @admin.register(PointItem)
    class PointAdmin(admin.ModelAdmin):
        list_display = ('id', 'name', 'location', 'created_at')

    @admin.register(PolygonItem)
    class PolygonAdmin(admin.ModelAdmin):
        list_display = ('id', 'name', 'created_at')
