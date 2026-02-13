from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils.translation import gettext_lazy as _
from configs.settings.base import AUTH_USER_MODEL
from apps.common.models import TimeStampModel


class Profile(TimeStampModel):
    class Gender(models.TextChoices):
        MALE = "Male", "male"
        FEMALE = "Female", "female"
        OTHER = "Other", "other"

    user = models.OneToOneField(
        AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    bio = models.TextField(
        verbose_name=_("Biography"),
        default=_("Info about me..."),
        help_text=_("Say something about yourself"),
        null=True,
        blank=True,
    )
    age = models.IntegerField(
        verbose_name=_("Age"),
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(200)],
        null=True,
        blank=True,
    )
    gender = models.CharField(
        verbose_name=_("Gender"), choices=Gender.choices, default=Gender.OTHER
    )
    phone = models.CharField(
        verbose_name=_("Phone Number"),
        default=_("+233.."),
        max_length=15,
        null=True,
        blank=True,
    )
    address = models.CharField(
        verbose_name=_("Address"),
        default=_("Accra"),
        max_length=100,
        null=True,
        blank=True,
    )
    country = models.CharField(
        verbose_name=_("Country"),
        default=_("Ghana"),
        max_length=100,
        null=True,
        blank=True,
    )
    is_moderator = models.BooleanField(verbose_name=_("Is Moderator"), default=False)
    is_salesperson = models.BooleanField(
        verbose_name=_("Is Salesperson"), default=False
    )

    def __str__(self):
        return f"{self.user.email}'s profile"
