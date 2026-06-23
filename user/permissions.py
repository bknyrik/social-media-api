from typing import TYPE_CHECKING

from rest_framework.request import Request
from rest_framework.permissions import BasePermission


if TYPE_CHECKING:
    from rest_framework.views import APIView


class IsAdminOrAnonymous(BasePermission):

    def has_permission(self, request: Request, view: "APIView") -> bool:
        return bool(
            (request.user.is_authenticated and request.user.is_staff)
            or request.user.is_anonymous
        )
