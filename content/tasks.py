from datetime import datetime

from django.utils import timezone
from celery import shared_task

from content.models import Post, PostJSON


DATETIME_FORMAT = "%Y-%m-%d %H:%M"


@shared_task
def create_post_at_chosen_time() -> None:
    for post_creation_obj in PostJSON.objects.all():
        now = timezone.now().strftime(DATETIME_FORMAT)
        create_at = post_creation_obj.create_post_at.strftime(
            format=DATETIME_FORMAT
        )

        if now >= create_at:
            data = post_creation_obj.post_data
            hashtags = data.pop("hashtags", ())
            post = Post.objects.create(**data)

            post.hashtags.set(hashtags)
            post_creation_obj.delete()
