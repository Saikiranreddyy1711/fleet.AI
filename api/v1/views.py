from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from vehicles.models import Vehicle
from .serializers import VehicleSerializer

class VehicleListAPIView(generics.ListAPIView):
    """
    Part 7: REST API Foundation
    Returns paginated list of vehicles with their latest locations.
    Enforces Authentication automatically via DRF defaults.
    """
    queryset = Vehicle.objects.all().prefetch_related('location_history')
    serializer_class = VehicleSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        # Allow simple filtering via query params
        qs = super().get_queryset()
        status = self.request.query_params.get('status')
        if status:
            qs = qs.filter(status=status)
        return qs
