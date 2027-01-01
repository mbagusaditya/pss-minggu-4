from unittest.mock import patch

from django.test import TestCase

from catalog.models import Course
from catalog.tasks import build_course_summary
from users.models import User
from users.security import create_access_token


class CourseTaskTest(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(
            username="task_owner", password="test12345", role="LECTURER"
        )
        self.other = User.objects.create_user(
            username="task_other", password="test12345", role="LECTURER"
        )
        self.course = Course.objects.create(
            code="ASY01", title="Async Processing", lecturer=self.owner
        )
        self.url = f"/api/courses/{self.course.pk}/generate-summary"

    def auth(self, user):
        return {"HTTP_AUTHORIZATION": "Bearer " + create_access_token(user)}

    def test_summary(self):
        result = build_course_summary(self.course.pk)
        self.assertEqual(result["id"], self.course.pk)
        self.assertEqual(result["code"], "ASY01")

    @patch("catalog.api.build_course_summary.apply_async")
    def test_owner_can_queue(self, send_task):
        send_task.return_value.id = "test-task-id"
        r = self.client.post(self.url, **self.auth(self.owner))
        self.assertEqual(r.status_code, 202)
        self.assertEqual(r.json()["task_id"], "test-task-id")
        send_task.assert_called_once_with(args=[self.course.pk], retry=False)

    @patch("catalog.api.build_course_summary.apply_async")
    def test_other_lecturer_forbidden(self, send_task):
        r = self.client.post(self.url, **self.auth(self.other))
        self.assertEqual(r.status_code, 403)
        send_task.assert_not_called()

    @patch("catalog.api.build_course_summary.apply_async")
    def test_without_token(self, send_task):
        r = self.client.post(self.url)
        self.assertEqual(r.status_code, 401)
        send_task.assert_not_called()
