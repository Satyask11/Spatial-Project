from django.conf import settings
USE_SPATIAL = getattr(settings, 'USE_SPATIAL', True)

if USE_SPATIAL:
    from rest_framework_gis.serializers import GeoFeatureModelSerializer
    from .models import PointItem, PolygonItem

    class PointItemSerializer(GeoFeatureModelSerializer):
        class Meta:
            model = PointItem
            geo_field = 'location'
            fields = ('id', 'name', 'location', 'created_at')

    class PolygonItemSerializer(GeoFeatureModelSerializer):
        class Meta:
            model = PolygonItem
            geo_field = 'geom'
            fields = ('id', 'name', 'geom', 'created_at')
else:
    from rest_framework import serializers
    from .models import PointItem, PolygonItem

    class PointItemSerializer(serializers.ModelSerializer):
        class Meta:
            model = PointItem
            fields = ('id', 'name', 'location', 'created_at')

    class PolygonItemSerializer(serializers.ModelSerializer):
        class Meta:
            model = PolygonItem
            fields = ('id', 'name', 'geom', 'created_at')
