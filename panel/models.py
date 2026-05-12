from django.db import models


class Participant(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="First name")
    last_name = models.CharField(max_length=100, verbose_name="Last name")
    email = models.EmailField(unique=True, verbose_name="Email")
    age = models.IntegerField(null=True, blank=True, verbose_name="Age")
    gender = models.CharField(max_length=50, blank=True, verbose_name="Gender")
    availability = models.TextField(blank=True, verbose_name="Availability")
    notes = models.TextField(blank=True, verbose_name="Notes")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created at")

    class Meta:
        verbose_name = "Participant"
        verbose_name_plural = "Participants"
        ordering = ["last_name", "first_name"]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Study(models.Model):
    title = models.CharField(max_length=200, verbose_name="Title")
    description = models.TextField(blank=True, verbose_name="Description")
    target_group = models.TextField(blank=True, verbose_name="Target group")
    study_link = models.URLField(blank=True, verbose_name="Study link")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created at")

    participants = models.ManyToManyField(
        Participant,
        through="Participation",
        related_name="studies",
        verbose_name="Participants",
    )

    class Meta:
        verbose_name = "Study"
        verbose_name_plural = "Studies"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class Participation(models.Model):
    STATUS_CHOICES = [
        ("invited", "Invited"),
        ("participated", "Participated"),
        ("no_show", "No Show"),
        ("excluded", "Excluded"),
    ]

    participant = models.ForeignKey(
        Participant,
        on_delete=models.CASCADE,
        verbose_name="Participant",
    )
    study = models.ForeignKey(
        Study,
        on_delete=models.CASCADE,
        verbose_name="Study",
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="invited",
        verbose_name="Status",
    )
    invitation_sent_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Invitation sent at",
    )
    participated_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Participated at",
    )
    quality_score = models.IntegerField(
        null=True,
        blank=True,
        verbose_name="Quality score",
    )
    notes = models.TextField(blank=True, verbose_name="Notes")

    class Meta:
        verbose_name = "Participation"
        verbose_name_plural = "Participations"
        unique_together = ("participant", "study")
        ordering = ["study", "participant"]

    def __str__(self):
        return f"{self.participant} - {self.study} - {self.status}"