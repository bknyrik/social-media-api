from drf_spectacular.openapi import OpenApiExample


CONTENT_IS_BLANK_EXAMPLE = OpenApiExample(
    name="Content is blank",
    value={"content": ["This field may not be blank."]}
)

POST_INVALID_PK_EXAMPLE = OpenApiExample(
    name="Post invalid pk",
    value={"post": ["Invalid pk \"0\" - object does not exist."]}
)

NAME_IS_BLANK_EXAMPLE = OpenApiExample(
    name="Name is blank",
    value={"name": ["This field may not be blank."]}
)

HASHTAG_EXISTS_EXAMPLE = OpenApiExample(
    name="Hashtag exists",
    value={"name": ["hashtag with this name already exists."]}
)

NAME_DOESNT_MATCH_THE_PATTERN = OpenApiExample(
    name="Name doesnt match the pattern",
    value={
        "name": [
            "The name must start and end of lowercase letters and/or digits"
            " (minimum 2), separated by single dashes."
        ]
    }
)

USERNAME_IS_BLANK_EXAMPLE = OpenApiExample(
    name="Username is blank",
    value={"username": ["This field may not be blank."]}
)

FOLLOWINGS_HAVE_INVALID_PK_EXAMPLE = OpenApiExample(
    name="Followings have invalid pk",
    value={"followings": ["Invalid pk \"0\" - object does not exist."]}
)

IMAGE_IS_NOT_FILE = OpenApiExample(
    name="Image is not a file",
    value={
        "image": [
            "The submitted data was not a file. Check the encoding type on the form."
        ]
    }
)

MARITAL_STATUS_INVALID_CHOICE_EXAMPLE = OpenApiExample(
    name="Marital status invalid choice",
    value={"marital_status": ["\"EXAMPLE\" is not a valid choice."]}
)

GENDER_INVALID_CHOICE_EXAMPLE = OpenApiExample(
    name="Gender invalid choice",
    value={"gender": ["\"EXAMPLE\" is not a valid choice."]}
)

BIRTH_DATE_WRONG_FORMAT_EXAMPLE = OpenApiExample(
    name="Birth date has wrong format",
    value={
        "birth_date": [
            "Date has wrong format. "
            "Use one of these formats instead: YYYY-MM-DD."
        ]
    }
)

FIRST_NAME_IS_BLANK = OpenApiExample(
    name="First name is blank",
    value={"first_name": ["This field may not be blank."]}
)

LAST_NAME_IS_BLANK = OpenApiExample(
    name="Last name is blank",
    value={"last_name": ["This field may not be blank."]}
)

PROFILE_EXISTS_EXAMPLE = OpenApiExample(
    name="Profile exists with this username",
    value={"username": ["profile with this username already exists."]}
)

CREATION_DATE_IS_INVALID = OpenApiExample(
    name="Creation date is invalid",
    value={"creation_date": ["Enter a valid date."]}
)

HASHTAGS_INVALID_CHOICE_EXAMPLE = OpenApiExample(
    name="Hashtags invalid choice",
    value={
        "hashtags": [
            "Select a valid choice. 1111 is not one of the available choices."
        ]
    }
)

TITLE_IS_BLANK = OpenApiExample(
    name="Title is blank",
    value={"title": ["This field may not be blank."]}
)

CONTENT_IS_BLANK = OpenApiExample(
    name="Content is blank",
    value={"content": ["This field may not be blank."]}
)

CREATION_DATE_HAS_WRONG_FORMAT_EXAMPLE = OpenApiExample(
    name="Creation date has wrong format",
    value={
        "creation_date": (
            "Datetime has wrong format. "
            "Use one of these formats instead: "
            "YYYY-MM-DDThh:mm[:ss[.uuuuuu]][+HH:MM|-HH:MM|Z]."
        )
    }
)

HASHTAGS_INVALID_PK = OpenApiExample(
    name="Hashtags invalid pk",
    value={"hashtags": ["Invalid pk \"0\" - object does not exist."],}
)

BIRTH_DATE_IS_INVALID_EXAMPLE = OpenApiExample(
    name="Birth date is invalid",
    value={"birth_date": ["Enter a valid date."]}
)
