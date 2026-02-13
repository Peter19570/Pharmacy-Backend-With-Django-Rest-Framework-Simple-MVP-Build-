import django_filters
from .models import Sale


class SaleFilterSet(django_filters.FilterSet):
    status = django_filters.CharFilter(lookup_expr="iexact")
    payment_method = django_filters.ChoiceFilter(lookup_expr="iexact")

    class Meta:
        model = Sale
        fields = [
            "transaction_code",
            "payment_method",
            "status",
        ]
