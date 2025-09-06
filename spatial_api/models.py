from django.conf import settings
from django.db import models
try:
    from django.contrib.gis.db import models as geomodels
except Exception:
    geomodels = None

USE_SPATIAL = getattr(settings, 'USE_SPATIAL', True)

if USE_SPATIAL and geomodels is not None:
    class PointItem(models.Model):
        name = models.CharField(max_length=200, blank=True)
        location = geomodels.PointField(srid=4326)
        created_at = models.DateTimeField(auto_now_add=True)
        def __str__(self):
            return f"{self.name} ({self.location.x}, {self.location.y})"

    class PolygonItem(models.Model):
        name = models.CharField(max_length=200, blank=True)
        geom = geomodels.PolygonField(srid=4326)
        created_at = models.DateTimeField(auto_now_add=True)
        def __str__(self):
            return self.name or f"Polygon {self.pk}"
else:
    # Fallback: store GeoJSON in JSONField (no native spatial types)
    class PointItem(models.Model):
        name = models.CharField(max_length=200, blank=True)
        # {"type":"Point","coordinates":[lon,lat]}
        location = models.JSONField()
        created_at = models.DateTimeField(auto_now_add=True)
        def __str__(self):
            coords = self.location.get('coordinates') if isinstance(self.location, dict) else None
            return f"{self.name} {coords}"

    class PolygonItem(models.Model):
        name = models.CharField(max_length=200, blank=True)
        # GeoJSON Polygon stored as JSON
        geom = models.JSONField()
        created_at = models.DateTimeField(auto_now_add=True)
        def __str__(self):
            return self.name or f"Polygon {self.pk}"
