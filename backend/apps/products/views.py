from rest_framework import generics, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .permissions import IsAdmin, IsModerator
from .filters import ProductFilterSet
from apps.common.pagination import ProductPagination
from .serializers import ProductSerializer
from .models import Product


class ProductListView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    pagination_class = ProductPagination
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter,
        DjangoFilterBackend,
    ]
    search_fields = ["name", "category", "description"]
    ordering_fields = ["quantity", "name", "low_stock_threshold", "expiration_date"]
    filterset_class = ProductFilterSet

    def get_permissions(self):
        if self.request.method == "POST":
            return [(IsAdmin | IsModerator)()]
        return [permissions.AllowAny()]


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdmin, IsModerator]
    lookup_field = "id"

    def get_permissions(self):
        if self.request.method == "GET":
            return [permissions.AllowAny()]
        return [(IsAdmin | IsModerator)()]
