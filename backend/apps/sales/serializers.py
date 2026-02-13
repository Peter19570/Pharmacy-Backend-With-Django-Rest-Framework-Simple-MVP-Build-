from rest_framework import serializers
from apps.sale_items.serializers import SaleItemSerializer
from .models import Sale
from apps.sale_items.models import SaleItem
from django.db import transaction
from django.db.models import F


class SaleSerializer(serializers.ModelSerializer):
    items = SaleItemSerializer(many=True)

    @transaction.atomic
    def create(self, validated_data):
        items_data = validated_data.pop("items")
        sale = Sale.objects.create(**validated_data)

        total = 0
        for item_data in items_data:
            product = item_data.get("product")
            sell_quantity = item_data.get("quantity_sold")

            if product.quantity < sell_quantity:
                raise serializers.ValidationError(
                    {
                        "product_quantity": f"Insuffiecient quantity for {product.name}. Available quantity: {product.quantity}"
                    }
                )

            item = SaleItem.objects.create(sale=sale, **item_data)
            total += item.total_price

            product = item.product
            product.quantity = F("quantity") - item.quantity_sold
            product.save()

        sale.total_amount = total
        sale.change_due = sale.amount_paid - sale.total_amount

        if sale.change_due < 0:
            raise serializers.ValidationError({"amount_paid": f"Insuffiecient Amount"})

        sale.save()
        return sale

    class Meta:
        model = Sale
        fields = [
            "id",
            "transaction_code",
            "items",
            "total_amount",
            "amount_paid",
            "change_due",
            "payment_method",
            "status",
            "created_at",
            "user",
        ]
        read_only_fields = [
            "transaction_code",
            "total_amount",
            "change_due",
            "status",
            "user",
            "created_at",
        ]


class SaleDetailSerializer(serializers.ModelSerializer):
    items = SaleItemSerializer(many=True, read_only=True)

    @transaction.atomic
    def update(self, instance, validated_data):
        new_status = validated_data.pop("status")

        if new_status == "Cancelled" and instance.status != "Cancelled":
            instance.status = "Cancelled"
            for item in instance.items.all():
                product = item.product
                product.quantity += item.quantity_sold
                product.save()

        return super().update(instance, validated_data)

    class Meta:
        model = Sale
        fields = [
            "id",
            "transaction_code",
            "items",
            "total_amount",
            "amount_paid",
            "change_due",
            "payment_method",
            "status",
            "created_at",
            "user",
        ]
        read_only_fields = [
            "id",
            "transaction_code",
            "items",
            "total_amount",
            "amount_paid",
            "change_due",
            "payment_method",
            "created_at",
            "user",
        ]
