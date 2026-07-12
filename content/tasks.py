from celery import shared_task
from django_celery_beat.models import ClockedSchedule

from content.models import Post


@shared_task
def create_post(post_data: dict) -> None:
    hashtags = post_data.pop("hashtags")
    schedule_id = post_data.pop("schedule_id")

    post = Post.objects.create(**post_data)
    post.hashtags.set(hashtags)
    post.save()

    ClockedSchedule.objects.filter(pk=schedule_id).delete()
