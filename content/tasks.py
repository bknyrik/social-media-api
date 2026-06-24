from datetime import datetime

from celery import shared_task

from content.models import Post, PostCreation


DATETIME_FORMAT = "%Y-%m-%d %H:%M"


@shared_task
def create_post_at_chosen_time() -> None:
    for post_creation_obj in PostCreation.objects.all():
        now = datetime.now().strftime(DATETIME_FORMAT)
        create_at = post_creation_obj.create_at.strftime(DATETIME_FORMAT)

        if now == create_at:
            Post.objects.create(**post_creation_obj.data)
            post_creation_obj.delete()
