from rest_framework import status
from drf_spectacular.openapi import OpenApiResponse, OpenApiTypes

from openapi.content import examples
from openapi.user import (
    examples as user_examples,
    responses as user_responses
)
from content import serializers


USER_IS_NOT_ADMIN = OpenApiResponse(
    description="User is not admin to perform this action.",
    response=user_examples.HTTP_403_FORBIDDEN_EXAMPLE
)


DOESNT_HAVE_PROFILE_OR_BELONG_TO_PROFILE = OpenApiResponse(
    description=(
        "User doesn't have profile "
        "or this record doesn't belong to current profile"
        " to perform this action."
    ),
    response=user_examples.HTTP_403_FORBIDDEN_EXAMPLE
)

USER_DOESNT_HAVE_PROFILE = OpenApiResponse(
    description="User doesn't have profile to perform this action.",
    response=user_examples.HTTP_403_FORBIDDEN_EXAMPLE
)

GOT_COMMENTS_INFO = OpenApiResponse(
    description="Got information about comments",
    response=serializers.CommentListRetrieveSerializer
)

POST_INVALID_CHOICE = OpenApiResponse(
    description="Invalid post choice.",
    response={
        "example": {
            "post": [
                "Select a valid choice. "
                "That choice is not one of the available choices."
            ]
        }
    }
)

PAGE_NOT_FOUND = OpenApiResponse(
    description="Page not found.",
    response={"example": {"detail": "Invalid page."}}
)


COMMENT_LIST_RESPONSES = {
    status.HTTP_200_OK: GOT_COMMENTS_INFO,
    status.HTTP_400_BAD_REQUEST: POST_INVALID_CHOICE,
    status.HTTP_404_NOT_FOUND: PAGE_NOT_FOUND
}

COMMENT_IS_CREATED = OpenApiResponse(
    description="Got information about created comment.",
    response=serializers.CommentSerializer
)

COMMENT_INVALID_DATA = OpenApiResponse(
    description="Got invalid comment input data.",
    response=OpenApiTypes.OBJECT,
    examples=[
        examples.CONTENT_IS_BLANK_EXAMPLE,
        examples.POST_INVALID_PK_EXAMPLE
    ]
)

USER_DOESNT_HAVE_PROFILE = OpenApiResponse(
    description="User doesn't have a profile to perform this action.",
    response=user_examples.HTTP_403_FORBIDDEN_EXAMPLE,
)

COMMENT_CREATE_RESPONSES = {
    status.HTTP_201_CREATED: COMMENT_IS_CREATED,
    status.HTTP_400_BAD_REQUEST: COMMENT_INVALID_DATA,
    status.HTTP_401_UNAUTHORIZED: user_responses.USER_IS_NOT_AUTHORIZED,
    status.HTTP_403_FORBIDDEN: USER_DOESNT_HAVE_PROFILE
}

GOT_COMMENT_INFO = OpenApiResponse(
    description="Got information about comment",
    response=serializers.CommentListRetrieveSerializer
)

COMMENT_NOT_FOUND = OpenApiResponse(
    description="Comment not found.",
    response={"example": {"detail": "No Comment matches the given query."}}
)

COMMENT_RETRIEVE_RESPONSES = {
    status.HTTP_200_OK: GOT_COMMENT_INFO,
    status.HTTP_404_NOT_FOUND: COMMENT_NOT_FOUND
}

COMMENT_IS_UPDATED = COMMENT_IS_CREATED

COMMENT_UPDATE_RESPONSES = {
    status.HTTP_200_OK: COMMENT_IS_UPDATED,
    status.HTTP_400_BAD_REQUEST: COMMENT_INVALID_DATA,
    status.HTTP_401_UNAUTHORIZED: user_responses.USER_IS_NOT_AUTHORIZED,
    status.HTTP_403_FORBIDDEN: DOESNT_HAVE_PROFILE_OR_BELONG_TO_PROFILE,
    status.HTTP_404_NOT_FOUND: COMMENT_NOT_FOUND
}

COMMENT_PARTIAL_UPDATE_RESPONSES = COMMENT_UPDATE_RESPONSES

COMMENT_DESTROY_RESPONSES = {
    status.HTTP_204_NO_CONTENT: None,
    status.HTTP_401_UNAUTHORIZED: user_responses.USER_IS_NOT_AUTHORIZED,
    status.HTTP_403_FORBIDDEN: DOESNT_HAVE_PROFILE_OR_BELONG_TO_PROFILE,
    status.HTTP_404_NOT_FOUND: COMMENT_NOT_FOUND,
}

GOT_HASHTAGS_INFO = OpenApiResponse(
    description="Got information about hashtags",
    response=serializers.HashtagSerializer
)

HASHTAG_LIST_RESPONSES = {
    status.HTTP_200_OK: GOT_HASHTAGS_INFO,
    status.HTTP_404_NOT_FOUND: PAGE_NOT_FOUND,
}

HASHTAG_INVALID_DATA = OpenApiResponse(
    description="Invalid hashtag input data",
    response=OpenApiTypes.OBJECT,
    examples=[
        examples.NAME_IS_BLANK_EXAMPLE,
        examples.HASHTAG_EXISTS_EXAMPLE,
        examples.NAME_DOESNT_MATCH_THE_PATTERN
    ]
)

GOT_HASHTAG_INFO = OpenApiResponse(
    description="Got information about hashtag",
    response=serializers.HashtagSerializer
)

HASHTAG_CREATE_RESPONSES = {
    status.HTTP_201_CREATED: GOT_HASHTAG_INFO,
    status.HTTP_400_BAD_REQUEST: HASHTAG_INVALID_DATA,
    status.HTTP_401_UNAUTHORIZED: user_responses.USER_IS_NOT_AUTHORIZED,
    status.HTTP_403_FORBIDDEN: USER_IS_NOT_ADMIN
}

HASHTAG_NOT_FOUND = OpenApiResponse(
    description="Hashtag not found",
    response={"example": {"detail": "No Hashtag matches the given query."}}
)

HASHTAG_RETRIEVE_RESPONSES = {
    status.HTTP_200_OK: GOT_HASHTAG_INFO,
    status.HTTP_404_NOT_FOUND: HASHTAG_NOT_FOUND
}

HASHTAG_UPDATE_RESPONSES = {
    status.HTTP_200_OK: GOT_HASHTAG_INFO,
    status.HTTP_400_BAD_REQUEST: HASHTAG_INVALID_DATA,
    status.HTTP_401_UNAUTHORIZED: user_responses.USER_IS_NOT_AUTHORIZED,
    status.HTTP_403_FORBIDDEN: USER_IS_NOT_ADMIN,
    status.HTTP_404_NOT_FOUND: HASHTAG_NOT_FOUND
}

HASHTAG_PARTIAL_UPDATE_RESPONSES = HASHTAG_UPDATE_RESPONSES

HASHTAG_DESTROY_RESPONSES = {
    status.HTTP_204_NO_CONTENT: None,
    status.HTTP_401_UNAUTHORIZED: user_responses.USER_IS_NOT_AUTHORIZED,
    status.HTTP_403_FORBIDDEN: USER_IS_NOT_ADMIN,
    status.HTTP_404_NOT_FOUND: HASHTAG_NOT_FOUND,
}

GOT_LIKES_INFO = OpenApiResponse(
    description="Got information about likes of current user profile.",
    response=serializers.LikeListSerializer
)

LIKE_LIST_RESPONSES = {
    status.HTTP_200_OK: GOT_LIKES_INFO,
    status.HTTP_401_UNAUTHORIZED: user_responses.USER_IS_NOT_AUTHORIZED,
    status.HTTP_403_FORBIDDEN: USER_DOESNT_HAVE_PROFILE,
    status.HTTP_404_NOT_FOUND: PAGE_NOT_FOUND
}

GOT_LIKE_INFO = OpenApiResponse(
    description="Got information about like",
    response=serializers.LikeSerializer
)

LIKE_INVALID_DATA = OpenApiResponse(
    description="Invalid like input data",
    response=OpenApiTypes.OBJECT,
    examples=[examples.POST_INVALID_PK_EXAMPLE]
)

LIKE_CREATE_RESPONSES = {
    status.HTTP_201_CREATED: GOT_LIKE_INFO,
    status.HTTP_400_BAD_REQUEST: LIKE_INVALID_DATA,
    status.HTTP_401_UNAUTHORIZED: user_responses.USER_IS_NOT_AUTHORIZED,
    status.HTTP_403_FORBIDDEN: USER_DOESNT_HAVE_PROFILE
}

LIKE_NOT_FOUND = OpenApiResponse(
    description="Like not found",
    response={"example": {"detail": "No Like matches the given query."}}
)

LIKE_DESTROY_RESPONSES = {
    status.HTTP_204_NO_CONTENT: None,
    status.HTTP_401_UNAUTHORIZED: user_responses.USER_IS_NOT_AUTHORIZED,
    status.HTTP_403_FORBIDDEN: USER_DOESNT_HAVE_PROFILE,
    status.HTTP_404_NOT_FOUND: LIKE_NOT_FOUND
}

GOT_PROFILE_INFO = OpenApiResponse(
    description="Got information about profile",
    response=serializers.ProfileListRetrieveSerializer
)

PROFILE_MANAGE_RETRIEVE_RESPONSES = {
    status.HTTP_200_OK: GOT_PROFILE_INFO,
    status.HTTP_401_UNAUTHORIZED: user_responses.USER_IS_NOT_AUTHORIZED,
    status.HTTP_403_FORBIDDEN: USER_DOESNT_HAVE_PROFILE,
}

PROFILE_INVALID_DATA = OpenApiResponse(
    description="Invalid profile input data",
    response=OpenApiTypes.OBJECT,
    examples=[
        examples.USERNAME_IS_BLANK_EXAMPLE,
        examples.FIRST_NAME_IS_BLANK,
        examples.LAST_NAME_IS_BLANK,
        examples.PROFILE_EXISTS_EXAMPLE,
        examples.BIRTH_DATE_WRONG_FORMAT_EXAMPLE,
        examples.MARITAL_STATUS_INVALID_CHOICE_EXAMPLE,
        examples.GENDER_INVALID_CHOICE_EXAMPLE,
        examples.BIRTH_DATE_WRONG_FORMAT_EXAMPLE,
        examples.IMAGE_IS_NOT_FILE,
        examples.FOLLOWINGS_HAVE_INVALID_PK_EXAMPLE,
    ]
)

GOT_DETAILED_PROFILE_INFO = OpenApiResponse(
    description="Got detailed information about profile",
    response=serializers.ProfileSerializer
)

PROFILE_UPDATE_RESPONSES = {
    status.HTTP_200_OK: GOT_DETAILED_PROFILE_INFO,
    status.HTTP_400_BAD_REQUEST: PROFILE_INVALID_DATA,
    status.HTTP_401_UNAUTHORIZED: user_responses.USER_IS_NOT_AUTHORIZED,
    status.HTTP_403_FORBIDDEN: USER_DOESNT_HAVE_PROFILE,
}

PROFILE_PARTIAL_UPDATE_RESPONSES = PROFILE_UPDATE_RESPONSES

PROFILE_DESTROY_RESPONSES = {
    status.HTTP_204_NO_CONTENT: None,
    status.HTTP_401_UNAUTHORIZED: user_responses.USER_IS_NOT_AUTHORIZED,
    status.HTTP_403_FORBIDDEN: USER_DOESNT_HAVE_PROFILE,
}

GOT_POSTS_INFO = OpenApiResponse(
    description="Got information about posts",
    response=serializers.PostListRetrieveSerializer,
)

POST_LIST_INVALID_PARAMETERS = OpenApiResponse(
    description="Invalid parameters",
    response=OpenApiTypes.OBJECT,
    examples=[
        examples.CREATION_DATE_IS_INVALID,
        examples.HASHTAGS_INVALID_CHOICE_EXAMPLE,
    ]
)

POST_LIST_RESPONSES = {
    status.HTTP_200_OK: GOT_POSTS_INFO,
    status.HTTP_400_BAD_REQUEST: POST_LIST_INVALID_PARAMETERS,
    status.HTTP_404_NOT_FOUND: PAGE_NOT_FOUND
}

GOT_DETAILED_POST_INFO = OpenApiResponse(
    description="Got information about post",
    response=serializers.PostSerializer
)

POST_CREATE_INVALID_DATA = OpenApiResponse(
    description="Invalid post input data",
    response=OpenApiTypes.OBJECT,
    examples=[
        examples.CREATION_DATE_HAS_WRONG_FORMAT_EXAMPLE,
        examples.CONTENT_IS_BLANK,
        examples.TITLE_IS_BLANK,
        examples.HASHTAGS_INVALID_PK,
        examples.IMAGE_IS_NOT_FILE
    ]
)

POST_CREATE_ACCEPTED = OpenApiResponse(
    description="Post will be created at chosen time.",
    response={
        "example": {
            "accepted": "Post 'title' will be created at 'creation_date'"
        }
    }
)

POST_CREATE_RESPONSES = {
    status.HTTP_201_CREATED: GOT_DETAILED_POST_INFO,
    status.HTTP_202_ACCEPTED: POST_CREATE_ACCEPTED,
    status.HTTP_400_BAD_REQUEST: POST_CREATE_INVALID_DATA,
    status.HTTP_401_UNAUTHORIZED: user_responses.USER_IS_NOT_AUTHORIZED,
    status.HTTP_403_FORBIDDEN: USER_DOESNT_HAVE_PROFILE
}

GOT_POST_INFO = OpenApiResponse(
    description="Got information about post",
    response=serializers.PostListRetrieveSerializer
)

POST_NOT_FOUND = OpenApiResponse(
    description="Post not found",
    response={"example": {"detail": "No Like matches the given query."}}
)

POST_RETRIEVE_RESPONSES = {
    status.HTTP_200_OK: GOT_POST_INFO,
    status.HTTP_404_NOT_FOUND: POST_NOT_FOUND
}

POST_UPDATE_INVALID_DATA = OpenApiResponse(
    description="Invalid post input data",
    response=OpenApiTypes.OBJECT,
    examples=[
        examples.CONTENT_IS_BLANK,
        examples.TITLE_IS_BLANK,
        examples.HASHTAGS_INVALID_PK,
        examples.IMAGE_IS_NOT_FILE
    ]
)

POST_UPDATE_RESPONSES = {
    status.HTTP_200_OK: GOT_DETAILED_POST_INFO,
    status.HTTP_400_BAD_REQUEST: POST_UPDATE_INVALID_DATA,
    status.HTTP_401_UNAUTHORIZED: user_responses.USER_IS_NOT_AUTHORIZED,
    status.HTTP_403_FORBIDDEN: DOESNT_HAVE_PROFILE_OR_BELONG_TO_PROFILE,
    status.HTTP_404_NOT_FOUND: POST_NOT_FOUND
}

POST_PARTIAL_UPDATE_RESPONSES = POST_UPDATE_RESPONSES

POST_DESTROY_RESPONSES = {
    status.HTTP_204_NO_CONTENT: None,
    status.HTTP_401_UNAUTHORIZED: user_responses.USER_IS_NOT_AUTHORIZED,
    status.HTTP_403_FORBIDDEN: DOESNT_HAVE_PROFILE_OR_BELONG_TO_PROFILE,
    status.HTTP_404_NOT_FOUND: POST_NOT_FOUND,
}

GOT_PROFILES_INFO = OpenApiResponse(
    description="Got information about posts",
    response=serializers.PostListRetrieveSerializer
)

PROFILE_LIST_INVALID_PARAMETERS = OpenApiResponse(
    description="Invalid parameters",
    response=OpenApiTypes.OBJECT,
    examples=[
        examples.MARITAL_STATUS_INVALID_CHOICE_EXAMPLE,
        examples.GENDER_INVALID_CHOICE_EXAMPLE,
        examples.BIRTH_DATE_IS_INVALID_EXAMPLE
    ]
)

PROFILE_LIST_RESPONSES = {
    status.HTTP_200_OK: GOT_PROFILES_INFO,
    status.HTTP_400_BAD_REQUEST: PROFILE_LIST_INVALID_PARAMETERS,
    status.HTTP_404_NOT_FOUND: PAGE_NOT_FOUND
}

USER_ALREADY_HAS_PROFILE = OpenApiResponse(
    description=(
        "User already has profile, so he/she can't perform this action"
    ),
    response=serializers.ProfileSerializer
)

PROFILE_CREATE_RESPONSES = {
    status.HTTP_201_CREATED: GOT_DETAILED_PROFILE_INFO,
    status.HTTP_400_BAD_REQUEST: PROFILE_INVALID_DATA,
    status.HTTP_401_UNAUTHORIZED: user_responses.USER_IS_NOT_AUTHORIZED,
    status.HTTP_403_FORBIDDEN: USER_ALREADY_HAS_PROFILE,
}

PROFILE_NOT_FOUND = OpenApiResponse(
    description="Profile not found",
    response={"example": {"detail": "No Profile matches the given query."}}
)

PROFILE_RETRIEVE_RESPONSES = {
    status.HTTP_200_OK: GOT_PROFILE_INFO,
    status.HTTP_404_NOT_FOUND: PROFILE_NOT_FOUND
}
