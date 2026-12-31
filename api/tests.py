from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Task


class TaskApiTests(APITestCase):
    def test_task_list_is_public(self):
        response = self.client.get(reverse("task-list"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 0)

    def test_authenticated_user_can_create_task(self):
        user = get_user_model().objects.create_user(
            username="api-user", password="safe-password-123"
        )
        self.client.force_authenticate(user=user)
        response = self.client.post(
            reverse("task-list"),
            {"title": "Ship the API", "description": "Add production endpoints"},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Task.objects.filter(title="Ship the API").exists())

    def test_task_title_cannot_be_blank(self):
        user = get_user_model().objects.create_user(username="validator-user")
        self.client.force_authenticate(user=user)
        response = self.client.post(reverse("task-list"), {"title": "   "}, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

