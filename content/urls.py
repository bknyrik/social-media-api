from django.urls import path, include
from rest_framework.routers import DefaultRouter

from user.views import (
    ManageUserProfileAPIView,
    ProfileViewSet,
    PostViewSet,
    HashtagViewSet,
    CommentViewSet,
    LikeViewSet
)


router = DefaultRouter()
router.register("profiles", ProfileViewSet)
router.register("posts", PostViewSet)
router.register("hashtags", HashtagViewSet)
router.register("comments", CommentViewSet)
router.register("likes", LikeViewSet)


urlpatterns = [
    path(
        "me-profile/",
        ManageUserProfileAPIView.as_view(),
        name="user-manage-profile"
    ),
    path("", include(router.urls))
]

app_name = "content"
