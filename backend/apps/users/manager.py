from django.contrib.auth.base_user import BaseUserManager
from django.utils.translation import gettext_lazy as _


class CustomUserManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, email, password=None, **extra_kwargs):
        if not email:
            raise ValueError(_("Email is required"))

        email = self.normalize_email(email)
        user = self.model(email=email, **extra_kwargs)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_kwargs):
        extra_kwargs.setdefault("is_staff", True)
        extra_kwargs.setdefault("is_superuser", True)
        extra_kwargs.setdefault("is_active", True)
        extra_kwargs.setdefault("is_admin", True)

        if extra_kwargs.get("is_staff") is not True:
            raise ValueError(_("Superusers must have is_staff=True"))
        if extra_kwargs.get("is_superuser") is not True:
            raise ValueError(_("Superusers must have is is_superuser=True"))

        user = self.create_user(email, password, **extra_kwargs)
        return user
