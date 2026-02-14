from rest_framework import generics, filters, response, status
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from apps.common.pagination import SalePagination
from .permissions import IsAdmin, IsSalesPerson
from .filters import SaleFilterSet
from .serializers import SaleSerializer, SaleDetailSerializer
from .models import Sale


class SaleListView(generics.ListCreateAPIView):
    queryset = Sale.objects.prefetch_related("items").filter(deleted_at__isnull=True)
    serializer_class = SaleSerializer
    pagination_class = SalePagination
    filter_backends = [filters.OrderingFilter, DjangoFilterBackend]
    filterset_class = SaleFilterSet
    ordering_fields = ["payment_method"]

    def perform_create(self, serializer):
        return serializer.save(user=self.request.user)

    def get_permissions(self):
        return [(IsSalesPerson | IsAdmin)()]


class SaleDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Sale.objects.prefetch_related("items").filter(deleted_at__isnull=True)
    serializer_class = SaleDetailSerializer
    permission_classes = [IsSalesPerson, IsAdmin]
    lookup_field = "transaction_code"

    def perform_destroy(self, instance): 
        instance.deleted_at = timezone.now()
        instance.save()

    def get_permissions(self):
        return [(IsSalesPerson | IsAdmin)()]
