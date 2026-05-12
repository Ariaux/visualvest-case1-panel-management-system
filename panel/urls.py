from django.urls import path
from . import views

app_name = "panel"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("participants/", views.participant_list, name="participant_list"),
    path("studies/", views.study_list, name="study_list"),
    path("studies/<int:study_id>/", views.study_detail, name="study_detail"),
    path(
        "studies/<int:study_id>/add-participant/",
        views.add_participant_to_study,
        name="add_participant_to_study",
    ),
    path(
        "participations/<int:participation_id>/update-status/",
        views.update_participation_status,
        name="update_participation_status",
    ),
]