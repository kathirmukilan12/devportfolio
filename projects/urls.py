
from django.urls import path
from projects.views import project, project_detail, project_create, project_edit,project_delete

urlpatterns = [
    path("", project, name="project"),
    path("create/", project_create, name="project_create"),
    path("<int:project_id>/edit/", project_edit, name="project_edit"),
    path("<int:project_id>/delete/", project_delete, name="project_delete"),
    path("<int:project_id>/", project_detail, name="project_detail"),
]