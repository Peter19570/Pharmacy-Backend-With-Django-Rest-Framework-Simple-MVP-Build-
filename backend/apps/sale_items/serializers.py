from rest_framework import serializers
from .models import SaleItem


class SaleItemSerializer(serializers.ModelSerializer):
    product_name = serializers.ReadOnlyField(source="product.name")
    category = serializers.ReadOnlyField(source="product.category")

    class Meta:
        model = SaleItem
        fields = [
            "product_name",
            "category",
            "quantity_sold",
            "unit_price",
            "total_price",
            "product",
        ]
        read_only_fields = ["id", "created_at", "unit_price", "total_price"]
