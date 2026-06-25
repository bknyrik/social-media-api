from typing import TYPE_CHECKING

from rest_framework.request import Request
from rest_framework.permissions import BasePermission, SAFE_METHODS

from content import models


if TYPE_CHECKING:
    from rest_framework.views import APIView


class IsAdminOrAnonymous(BasePermission):

    def has_permission(self, request: Request, view: "APIView") -> bool:
        return bool(
            (request.user.is_authenticated and request.user.is_staff)
            or request.user.is_anonymous
        )


class HasProfile(BasePermission):

    def has_permission(self, request: Request, view: "APIView") -> bool:
        return bool(
            request.user.is_authenticated
            and hasattr(request.user, "profile")
        )


class DoesntHaveProfileOrReadOnly(BasePermission):

    def has_permission(self, request: Request, view: "APIView") -> bool:
        return bool(
            (
                request.user.is_authenticated
                and not request.user.has_profile
            )
            or
            (
                request.method in SAFE_METHODS
                and (request.user.has_profile or request.user.is_anonymous)
            )
        )


class HasProfileToCreateOrReadOnly(BasePermission):

    def has_permission(self, request: Request, view: "APIView") -> bool:
        return bool(
            (
                request.user.is_authenticated
                and request.user.has_profile
                and request.method == "POST"
            )
            or request.method in SAFE_METHODS
        )


class HasProfileToPerformActionsOrReadOnly(BasePermission):

    def has_permission(self, request: Request, view: "APIView") -> bool:
        return bool(
            (
                request.user.is_authenticated
                and request.user.has_profile
            )
            or request.method in SAFE_METHODS
        )

    def has_object_permission(
        self,
        request: Request,
        view: "APIView",
        obj: models.Post | models.Comment
    ) -> bool:
        return bool(
            (
                request.user.is_authenticated
                and hasattr(request.user, "profile")
                and request.user.profile.pk == obj.profile.pk
            )
            or request.method in SAFE_METHODS
        )
