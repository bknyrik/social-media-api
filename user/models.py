from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext as _
from django.db import models


class Profile(models.Model):
    class MaritalStatusChoices(models.TextChoices):
        MARRIED = "MARRIED", _("Married")
        DIVORCED = "DIVORCED", _("Divorced")
        ACTIVELY_LOOKING = "ACTIVELY_LOOKING", _("Is actively looking")
        HAS_FRIEND = "HAS_FRIEND", _("Has a friend")
        NOT_SPECIFIED = "NOT_SPECIFIED", _("Not specified")

    image = models.ImageField(
        null=True,
        blank=True,
    )
    bio = models.TextField(null=True, blank=True)
    birth_date = models.DateField()
    marital_status = models.CharField(
        choices=MaritalStatusChoices,
        default=MaritalStatusChoices.NOT_SPECIFIED
    )
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )


class User(AbstractUser):
    ...
