from django.contrib import admin
from .models import Participant, Study, Participation


@admin.register(Participant)
class ParticipantAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "email", "age", "gender", "created_at")
    search_fields = ("first_name", "last_name", "email")
    list_filter = ("gender",)


@admin.register(Study)
class StudyAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at")
    search_fields = ("title",)


@admin.register(Participation)
class ParticipationAdmin(admin.ModelAdmin):
    list_display = ("participant", "study", "status", "quality_score")
    list_filter = ("status",)
    search_fields = (
        "participant__first_name",
        "participant__last_name",
        "participant__email",
        "study__title",
    )