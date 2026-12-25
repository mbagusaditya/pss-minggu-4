from django.core.cache import cache
from django.db import transaction


def invalidate_course_cache(course_id):
    keys = [
        f"course:detail:{course_id}",
        f"course:lessons:{course_id}",
        f"course:assignments:{course_id}",
    ]
    keys += [f"courses:list:limit:{n}" for n in range(1, 101)]
    transaction.on_commit(lambda: cache.delete_many(keys))


def invalidate_lessons_cache(course_id):
    key = f"course:lessons:{course_id}"
    transaction.on_commit(lambda: cache.delete(key))


def invalidate_assignments_cache(course_id):
    key = f"course:assignments:{course_id}"
    transaction.on_commit(lambda: cache.delete(key))
