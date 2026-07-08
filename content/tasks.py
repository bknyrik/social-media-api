import io
import base64

from django.core.files import File
from celery import shared_task
from django_celery_beat.models import ClockedSchedule

from content.models import Post


@shared_task
def create_post(post_data: dict) -> None:
    hashtags = post_data.pop("hashtags")
    image_data = post_data.pop("image_data", None)
    schedule_id = post_data.pop("schedule_id")

    post = Post.objects.create(**post_data)
    post.hashtags.set(hashtags)

    if image_data:
        image = io.BytesIO(base64.b64decode(image_data["data"].encode()))
        post.image.save(image_data["name"], File(image))

    post.save()

    ClockedSchedule.objects.filter(pk=schedule_id).delete()
