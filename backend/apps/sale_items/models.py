from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator
from apps.common.models import TimeStampModel
from apps.products.models import Product
from apps.sales.models import Sale
from decimal import Decimal


class SaleItem(TimeStampModel):
    product = models.ForeignKey(
        Product,
        on_delete=models.SET_NULL,
        related_name="product_items",
        null=True,
        blank=True,
    )
    sale = models.ForeignKey(
        Sale,
        on_delete=models.SET_NULL,
        related_name="items",
        null=True,
        blank=True,
    )
    quantity_sold = models.PositiveIntegerField(
        verbose_name=_("Quantity Sold"),
        default=0,
    )
    unit_price = models.DecimalField(
        verbose_name=_("Unit Price"),
        validators=[MinValueValidator(0)],
        default=0,
        decimal_places=2,
        max_digits=10,
    )
    total_price = models.DecimalField(
        verbose_name=_("Total Price"),
        validators=[MinValueValidator(0)],
        default=0,
        decimal_places=2,
        max_digits=10,
    )
    deleted_at = models.DateTimeField(
        verbose_name=_("Deleted At"), null=True, blank=True
    )

    def __str__(self):
        return f"{self.product.name}"

    def save(self, *args, **kwargs):
        self.unit_price = self.product.selling_price
        self.total_price = int(self.quantity_sold) * Decimal(self.unit_price)
        super().save(*args, **kwargs)
