from django.test import TestCase
from django.urls import reverse
from projects.models import Project


class ProjectCRUDTests(TestCase):

    def setUp(self):
        self.project = Project.objects.create(
            title="AQI Prediction",
            description="Predict air quality",
            link="https://example.com",
        )

    def test_project_list(self):
        response = self.client.get(reverse("project"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "AQI Prediction")

    def test_project_detail(self):
        response = self.client.get(
            reverse("project_detail", args=[self.project.id])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "AQI Prediction")

    def test_project_create(self):
        response = self.client.post(
            reverse("project_create"),
            {
                "title": "Django Test Project",
                "description": "Testing project creation",
                "link": "https://example.org",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Project.objects.filter(title="Django Test Project").exists()
        )

    def test_project_update(self):
        response = self.client.post(
            reverse("project_edit", args=[self.project.id]),
            {
                "title": "Updated AQI Prediction",
                "description": "Updated description",
                "link": "https://example.com",
            },
        )

        self.assertEqual(response.status_code, 302)

        self.project.refresh_from_db()
        self.assertEqual(self.project.title, "Updated AQI Prediction")

    def test_project_delete_requires_post(self):
        response = self.client.get(
            reverse("project_delete", args=[self.project.id])
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            Project.objects.filter(id=self.project.id).exists()
        )

    def test_project_delete(self):
        response = self.client.post(
            reverse("project_delete", args=[self.project.id])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            Project.objects.filter(id=self.project.id).exists()
        )
    def test_project_detail_not_found(self):
        response = self.client.get(
            reverse("project_detail", args=[9999])
        )

        self.assertEqual(response.status_code, 404)
    
    def test_project_create_invalid_data(self):
        initial_count = Project.objects.count()
        response = self.client.post(
        reverse("project_create"),
        {
            "title": "",
            "description": "Testing invalid submission",
            "link": "https://example.com",
        },
    )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Project.objects.count(), initial_count)
        self.assertContains(response, "This field is required.")

    def test_duplicate_project_creation(self):
        initial_count = Project.objects.count()

        data = {
            "title": "AQI Prediction",
            "description": "Predict air quality",
            "link": "https://example.com",
        }

        self.client.post(reverse("project_create"), data)
        self.client.post(reverse("project_create"), data)

        self.assertEqual(
            Project.objects.filter(title="AQI Prediction").count(),
            2,
        )

        self.assertEqual(
            Project.objects.count(),
            initial_count + 2,
        )