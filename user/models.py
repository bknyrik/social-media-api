from __future__ import annotations
import os
import uuid

from django.conf import settings
from django.contrib.auth.models import (
    AbstractUser,
    UserManager as DjangoUserManager
)
from django.contrib.auth.validators import UnicodeUsernameValidator
from django.core.validators import RegexValidator
from django.utils.translation import gettext as _
from django.utils.text import slugify
from django.db import models
from django.db.models import constraints


def create_custom_image_path(
    instance: Profile | Post,
    file_name: str
) -> str:
    _, ext = os.path.splitext(file_name)

    if isinstance(instance, Profile):
        image_category = "profile"
        dir_name = image_category + "s"
    else:
        image_category = "post"
        dir_name = image_category + "s"

    name = (
        instance.username if isinstance(instance, Profile)
        else instance.title
    )
    file_name = f"{slugify(name)}-{image_category}-{uuid.uuid4()}{ext}"
    return os.path.join(f"upload/images/{dir_name}/", file_name)


class Profile(models.Model):
    class MaritalStatusChoices(models.TextChoices):
        MARRIED = "MARRIED", _("Married")
        DIVORCED = "DIVORCED", _("Divorced")
        ACTIVELY_LOOKING = "ACTIVELY_LOOKING", _("Is actively looking")
        HAS_FRIEND = "HAS_FRIEND", _("Has a friend")
        NOT_SPECIFIED = "NOT_SPECIFIED", _("Not specified")

    class GenderChoices(models.TextChoices):
        MALE = "MALE", _("Male")
        FEMALE = "FEMALE", _("Female")
        GENDERLESS = "GENDERLESS", _("Genderless")

    username = models.CharField(
        max_length=150,
        unique=True,
        validators=(UnicodeUsernameValidator(),),
    )
    first_name = models.CharField(_("first name"), max_length=150)
    last_name = models.CharField(_("last name"), max_length=150)
    image = models.ImageField(
        null=True,
        blank=True,
        upload_to=create_custom_image_path
    )
    bio = models.TextField(null=True, blank=True)
    birth_date = models.DateField()
    marital_status = models.CharField(
        choices=MaritalStatusChoices,
        default=MaritalStatusChoices.NOT_SPECIFIED
    )
    gender = models.CharField(choices=GenderChoices,)
    created_at = models.DateField(auto_now_add=True)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )
    followers = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="follower_users",
        blank=True,
    )
    followings = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="following_users",
        blank=True,
    )

    class Meta:
        ordering = ("username",)

    def __str__(self) -> str:
        return self.username


class Hashtag(models.Model):
    NAME_REGEX_PATTERN = r"^[a-z0-9]{2,}(\-?[a-z0-9]+)*$"

    name = models.CharField(
        max_length=255,
        unique=True,
        validators=(
            RegexValidator(
                NAME_REGEX_PATTERN,
                message=(
                    "The name must start and end of lowercase letters"
                    " and/or digits (minimum 2), separated by single dashes."
                )
            ),
        )
    )

    class Meta:
        ordering = ("name",)

    def __str__(self) -> str:
        return self.name


class Post(models.Model):
    title = models.CharField(max_length=64)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(
        null=True,
        blank=True,
        upload_to=create_custom_image_path
    )
    hashtags = models.ManyToManyField(
        Hashtag,
        related_name="posts",
        blank=True
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts"
    )

    class Meta:
        ordering = ("-created_at",)

    @property
    def hashtags_display(self) -> str:
        return ", ".join(str(hashtag) for hashtag in self.hashtags.all())

    def __str__(self) -> str:
        return self.title


class Comment(models.Model):
    content = models.TextField()
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="comments"
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="comments"
    )

    def __str__(self) -> str:
        return self.content


class Like(models.Model):
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="likes"
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="likes"
    )

    class Meta:
        constraints = (
            constraints.UniqueConstraint(
                fields=("post", "user"),
                name="post_user_unique"
            ),
        )


class UserManager(DjangoUserManager):
    use_in_migrations = True

    def _create_user(
        self,
        email: str,
        password: str,
        **extra_fields
    ) -> User:
        if not email:
            raise ValueError("The given email must be set")

        email = self.normalize_email(email=email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)

        return user

    def create_user(
        self,
        email: str,
        password: str | None = None,
        **extra_fields
    ) -> User:
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        return self._create_user(
            email=email,
            password=password,
            **extra_fields
        )

    def create_superuser(
        self,
        email: str,
        password: str,
        **extra_fields
    ) -> User:
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if not extra_fields.get("is_staff"):
            raise ValueError("Superuser must have is_staff=True")

        if not extra_fields.get("is_superuser"):
            raise ValueError("Superuser must have is_superuser=True")

        return self._create_user(
            email=email,
            password=password,
            **extra_fields
        )


class User(AbstractUser):
    username = None
    first_name = None
    last_name = None
    email = models.EmailField(_("email address"), unique=True)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ()

    followers = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="follower_users",
        blank=True,
    )
    followings = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="following_users",
        blank=True,
    )
