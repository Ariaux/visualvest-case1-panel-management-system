from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.views.decorators.http import require_POST

from .models import Participant, Study, Participation


def dashboard(request):
    total_participants = Participant.objects.count()
    total_studies = Study.objects.count()
    total_participations = Participation.objects.count()

    invited_count = Participation.objects.filter(status="invited").count()
    participated_count = Participation.objects.filter(status="participated").count()
    no_show_count = Participation.objects.filter(status="no_show").count()
    excluded_count = Participation.objects.filter(status="excluded").count()

    recent_participations = Participation.objects.select_related(
        "participant", "study"
    ).order_by("-id")[:10]

    context = {
        "total_participants": total_participants,
        "total_studies": total_studies,
        "total_participations": total_participations,
        "invited_count": invited_count,
        "participated_count": participated_count,
        "no_show_count": no_show_count,
        "excluded_count": excluded_count,
        "recent_participations": recent_participations,
    }

    return render(request, "panel/dashboard.html", context)


def participant_list(request):
    query = request.GET.get("q", "").strip()

    participants = Participant.objects.all()

    if query:
        participants = participants.filter(
            Q(first_name__icontains=query)
            | Q(last_name__icontains=query)
            | Q(email__icontains=query)
            | Q(gender__icontains=query)
            | Q(availability__icontains=query)
            | Q(notes__icontains=query)
        )

    context = {
        "participants": participants,
        "query": query,
    }

    return render(request, "panel/participant_list.html", context)


def study_list(request):
    studies = Study.objects.all()

    context = {
        "studies": studies,
    }

    return render(request, "panel/study_list.html", context)


def study_detail(request, study_id):
    study = get_object_or_404(Study, id=study_id)

    participations = Participation.objects.select_related(
        "participant"
    ).filter(study=study)

    assigned_participant_ids = participations.values_list("participant_id", flat=True)

    available_participants = Participant.objects.exclude(
        id__in=assigned_participant_ids
    )

    invited_count = participations.filter(status="invited").count()
    participated_count = participations.filter(status="participated").count()
    no_show_count = participations.filter(status="no_show").count()
    excluded_count = participations.filter(status="excluded").count()

    context = {
        "study": study,
        "participations": participations,
        "available_participants": available_participants,
        "invited_count": invited_count,
        "participated_count": participated_count,
        "no_show_count": no_show_count,
        "excluded_count": excluded_count,
        "status_choices": Participation.STATUS_CHOICES,
    }

    return render(request, "panel/study_detail.html", context)


@require_POST
def update_participation_status(request, participation_id):
    participation = get_object_or_404(Participation, id=participation_id)

    new_status = request.POST.get("status")
    valid_statuses = [choice[0] for choice in Participation.STATUS_CHOICES]

    if new_status in valid_statuses:
        participation.status = new_status
        participation.save()

    return redirect("panel:study_detail", study_id=participation.study.id)


@require_POST
def add_participant_to_study(request, study_id):
    study = get_object_or_404(Study, id=study_id)

    participant_id = request.POST.get("participant_id")
    participant = get_object_or_404(Participant, id=participant_id)

    Participation.objects.get_or_create(
        participant=participant,
        study=study,
        defaults={"status": "invited"},
    )

    return redirect("panel:study_detail", study_id=study.id)