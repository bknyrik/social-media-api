from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
    TokenBlacklistView
)

from user.views import (
    RegisterUserAPIView,
    ManageUserAPIView,
    ProfileViewSet,
    ManageUserProfileAPIView,
    PostViewSet,
    LikePostAPIView,
    UnlikePostAPIView,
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
    path("register/", RegisterUserAPIView.as_view(), name="user-register"),
    path("me/", ManageUserAPIView.as_view(), name="user-manage"),
    path(
        "me/profile/",
        ManageUserProfileAPIView.as_view(),
        name="user-manage-profile"
    ),
    path("like/post/", LikePostAPIView.as_view(), name="like-post"),
    path("unlike/<int:pk>/post/", UnlikePostAPIView.as_view(), name="unlike-post"),
    path("auth/token/obtain/", TokenObtainPairView.as_view(), name="token-obtain"),
    path("auth/token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("auth/token/verify/", TokenVerifyView.as_view(), name="token-verify"),
    path("auth/token/blacklist/", TokenBlacklistView.as_view(), name="token-blacklist"),
    path("", include(router.urls))
]

app_name = "user"
