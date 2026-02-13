from django.dispatch import receiver
from django.db.models.signals import post_save
from configs.settings.base import AUTH_USER_MODEL
from .models import Profile


@receiver(post_save, sender=AUTH_USER_MODEL)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
