from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User


class RegistrationTests(TestCase):

    def test_registration_success(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "testuser",
                "email": "test@example.com",
                "password1": "StrongPass123!@#",
                "password2": "StrongPass123!@#",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            User.objects.filter(username="testuser").exists()
        )

    def test_registration_password_mismatch(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "testuser2",
                "email": "test2@example.com",
                "password1": "StrongPass123!@#",
                "password2": "DifferentPass123!@#",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(
            User.objects.filter(username="testuser2").exists()
        )