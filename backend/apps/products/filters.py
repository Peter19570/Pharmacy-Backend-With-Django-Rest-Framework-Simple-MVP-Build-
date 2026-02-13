import django_filters
from .models import Product


class ProductFilterSet(django_filters.FilterSet):
    category = django_filters.CharFilter(lookup_expr="iexact")
    max_price = django_filters.NumberFilter(
        field_name="selling_price", lookup_expr="lte", label='Maximum Selling Price'
    )
    min_price = django_filters.NumberFilter(
        field_name="selling_price", lookup_expr="gte", label='Minimum Selling Price'
    )

    class Meta:
        model = Product
        fields = ["category", "max_price", "min_price"]
