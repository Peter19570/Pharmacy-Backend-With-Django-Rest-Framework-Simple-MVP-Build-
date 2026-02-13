from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator
from django.utils import timezone
from configs.settings.base import AUTH_USER_MODEL
from apps.common.models import TimeStampModel
import uuid


def generate_transaction_code():
    return f'PHAR-{timezone.now().strftime("%y%m%d-%H%M%S-%f")}-{str(uuid.uuid4()).upper()[:4]}'


class Sale(TimeStampModel):
    class PaymentMethod(models.TextChoices):
        CASH = "Cash", "cash"
        MOMO = "Momo", "momo"
        CARD = "Card", "card"
        TRANSFER = "Transfer", "transfer"
        INSURANCE = "Insurance", "insurance"

    class Status(models.TextChoices):
        COMPLETED = "Completed", "completed"
        CANCELLED = "Cancelled", "cancelled"

    user = models.ForeignKey(
        AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="user_sales",
        blank=True,
        null=True,
    )
    transaction_code = models.CharField(
        verbose_name=_("Transaction Code"),
        default=generate_transaction_code,
        max_length=100,
        unique=True,
        editable=False,
    )
    total_amount = models.DecimalField(
        verbose_name=_("Total Amount of Items"),
        validators=[MinValueValidator(0)],
        decimal_places=2,
        max_digits=10,
        blank=True,
        null=True,
    )
    amount_paid = models.DecimalField(
        verbose_name=_("Amount Paid"),
        validators=[MinValueValidator(0)],
        decimal_places=2,
        max_digits=10,
        blank=True,
        null=True,
    )
    change_due = models.DecimalField(
        verbose_name=_("Change Due"),
        validators=[MinValueValidator(0)],
        decimal_places=2,
        max_digits=10,
        blank=True,
        null=True,
    )
    payment_method = models.CharField(
        verbose_name=_("Payment Method"),
        choices=PaymentMethod.choices,
        default=PaymentMethod.CASH,
    )
    status = models.CharField(
        verbose_name=_("Sale Status"),
        choices=Status.choices,
        default=Status.COMPLETED,
        help_text=_("Set whether sale is completed or cancelled"),
    )
    deleted_at = models.DateTimeField(
        verbose_name=_("Deleted At"), null=True, blank=True
    )

    def __str__(self):
        return f"{self.transaction_code}"

    class Meta:
        ordering = ["-created_at"]
