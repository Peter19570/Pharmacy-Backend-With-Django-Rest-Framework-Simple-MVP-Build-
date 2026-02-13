from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "sku",
            "description",
            "category",
            "purchase_price",
            "selling_price",
            "quantity",
            "low_stock_threshold",
            "expiration_date",
        ]
        read_only_fiels = ["id", "created_at", "updated_at"]
