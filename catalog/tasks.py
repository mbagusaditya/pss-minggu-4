import time

from celery import shared_task
from django.utils import timezone

from .models import Course


@shared_task
def add_numbers(a, b):
    time.sleep(3)
    return a + b


@shared_task
def build_course_summary(course_id):
    course = Course.objects.get(pk=course_id)
    summary = {
        "id": course.id,
        "code": course.code,
        "title": course.title,
        "is_active": course.is_active,
    }
    print("COURSE SUMMARY:", summary)
    return summary


@shared_task(bind=True, max_retries=3)
def demo_retry(self):
    if self.request.retries < 2:
        raise self.retry(
            exc=RuntimeError("Simulasi gangguan sementara"),
            countdown=2**self.request.retries,
        )
    return "Task berhasil setelah retry"


@shared_task
def lms_heartbeat():
    message = f"Simple LMS heartbeat: {timezone.now()}"
    print(message)
    return message
