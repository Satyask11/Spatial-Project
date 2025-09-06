from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.conf import settings
USE_SPATIAL = getattr(settings, 'USE_SPATIAL', True)

if USE_SPATIAL:
    from django.contrib.gis.geos import GEOSGeometry
else:
    GEOSGeometry = None

from .models import PointItem, PolygonItem
from .serializers import PointItemSerializer, PolygonItemSerializer

def _point_in_polygon(point, polygon_coords):
    """Simple ray-casting algorithm for point-in-polygon.
    point: (lon, lat)
    polygon_coords: list of linear rings (first is exterior), each ring is list of [lon, lat]
    Returns True if point inside polygon (ignores edge cases).
    """
    x, y = point
    inside = False
    exterior = polygon_coords[0]
    n = len(exterior)
    j = n - 1
    for i in range(n):
        xi, yi = exterior[i]
        xj, yj = exterior[j]
        intersect = ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi + 1e-12) + xi)
        if intersect:
            inside = not inside
        j = i
    return inside

class PointItemViewSet(viewsets.ModelViewSet):
    queryset = PointItem.objects.all()
    serializer_class = PointItemSerializer

    @action(detail=False, methods=['post'])
    def within_polygon(self, request):
        polygon_id = request.data.get('polygon_id')
        polygon_geojson = request.data.get('polygon_geojson')

        if polygon_id:
            try:
                poly = PolygonItem.objects.get(pk=polygon_id)
                if USE_SPATIAL:
                    polygon = poly.geom
                else:
                    polygon = poly.geom  # JSON
            except PolygonItem.DoesNotExist:
                return Response({'detail': 'Polygon not found.'}, status=status.HTTP_404_NOT_FOUND)
        elif polygon_geojson:
            if USE_SPATIAL:
                try:
                    polygon = GEOSGeometry(str(polygon_geojson))
                except Exception as e:
                    return Response({'detail': f'Invalid GeoJSON: {e}'}, status=status.HTTP_400_BAD_REQUEST)
            else:
                polygon = polygon_geojson
        else:
            return Response({'detail': 'Provide polygon_id or polygon_geojson.'}, status=status.HTTP_400_BAD_REQUEST)

        if USE_SPATIAL:
            points = PointItem.objects.filter(location__within=polygon)
            serializer = self.get_serializer(points, many=True)
            return Response(serializer.data)
        else:
            # polygon is JSON (GeoJSON). iterate points and check
            if not isinstance(polygon, dict) or polygon.get('type') != 'Polygon':
                return Response({'detail': 'Provide a GeoJSON Polygon in fallback mode.'}, status=status.HTTP_400_BAD_REQUEST)
            poly_coords = polygon.get('coordinates')
            points = PointItem.objects.all()
            inside_points = []
            for p in points:
                loc = p.location
                if not isinstance(loc, dict):
                    continue
                coords = loc.get('coordinates')
                if not coords:
                    continue
                if _point_in_polygon(tuple(coords), poly_coords):
                    inside_points.append(p)
            serializer = self.get_serializer(inside_points, many=True)
            return Response(serializer.data)


class PolygonItemViewSet(viewsets.ModelViewSet):
    queryset = PolygonItem.objects.all()
    serializer_class = PolygonItemSerializer

    @action(detail=True, methods=['get'])
    def points(self, request, pk=None):
        poly = self.get_object()
        if USE_SPATIAL:
            points = PointItem.objects.filter(location__within=poly.geom)
        else:
            poly_coords = poly.geom.get('coordinates') if isinstance(poly.geom, dict) else None
            points = []
            if poly_coords:
                for p in PointItem.objects.all():
                    loc = p.location
                    if not isinstance(loc, dict) or not loc.get('coordinates'):
                        continue
                    if _point_in_polygon(tuple(loc['coordinates']), poly_coords):
                        points.append(p)
        serializer = PointItemSerializer(points, many=True)
        return Response(serializer.data)
