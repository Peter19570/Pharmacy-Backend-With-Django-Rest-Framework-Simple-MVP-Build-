from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator
from apps.common.models import TimeStampModel


class Product(TimeStampModel):
    class Category(models.TextChoices):
        PRESCRIPTIONS = "Prescriptions", "prescriptions"
        OTC = "Otc", "otc"
        HYGIENE = "Hygiene", "hygiene"
        FIRST_AID = "First-Aid", "first-aid"
        VITAMINS = "Vitamins", "vitamins"
        MEDICAL_TOOLS = "Medical-Tools", "medical-tools"
        BABY_CARE = "Baby-Care", "baby-care"

    name = models.CharField(verbose_name=_("Product Name"), max_length=150)
    sku = models.CharField(
        verbose_name=_("Stock Keeping Unit"), unique=True, max_length=50
    )
    description = models.TextField(
        verbose_name=_("Product Description"), null=True, blank=True
    )
    category = models.CharField(
        verbose_name=_("Product Category"),
        choices=Category.choices,
        default=Category.PRESCRIPTIONS,
        max_length=14,
    )
    purchase_price = models.DecimalField(
        verbose_name=_("Purchase Price"),
        validators=[MinValueValidator(0)],
        default=0,
        decimal_places=2,
        max_digits=10,
    )
    selling_price = models.DecimalField(
        verbose_name=_("Selling Price"),
        validators=[MinValueValidator(0)],
        default=0,
        decimal_places=2,
        max_digits=10,
    )
    quantity = models.IntegerField(
        verbose_name=_("Quantity"),
        validators=[MinValueValidator(0)],
        default=0,
    )
    low_stock_threshold = models.IntegerField(
        verbose_name=_("Low Stock Threshold"),
        validators=[MinValueValidator(0)],
        default=10,
    )
    expiration_date = models.DateTimeField(
        verbose_name=_("Expiry Date"), null=True, blank=True
    )

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["-created_at"]
