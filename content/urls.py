from django.urls import path, include
from rest_framework.routers import DefaultRouter

from content import views
from user.views import (
    ManageUserProfileAPIView,
)


router = DefaultRouter()
router.register("profiles", views.ProfileViewSet)
router.register("posts", views.PostViewSet)
router.register("hashtags", views.HashtagViewSet)
router.register("comments", views.CommentViewSet)
router.register("likes", views.LikeViewSet)


urlpatterns = [
    path(
        "me-profile/",
        ManageUserProfileAPIView.as_view(),
        name="user-manage-profile"
    ),
    path("", include(router.urls))
]

app_name = "content"
