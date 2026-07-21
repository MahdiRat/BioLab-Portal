from django.urls import path

from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path(
    "create-project/",
    views.create_project,
    name="create_project"),
    path(
    "project/<int:project_id>/",
    views.project_detail,
    name="project_detail"),
    path(
    "project/<int:project_id>/edit/",
    views.edit_project,
    name="edit_project",
),
path(
    "project/<int:project_id>/delete/",
    views.delete_project,
    name="delete_project",
),

path(
    "project/<int:project_id>/upload/",
    views.upload_dataset,
    name="upload_dataset",
),

path(
        "dataset/<int:dataset_id>/delete/",
        views.delete_dataset,
        name="delete_dataset",
    ),
]


