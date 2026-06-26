from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom User Model
    """

    employee_number = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        null=True
    )

    phone = models.CharField(
        max_length=20,
        blank=True
    )

    profile_picture = models.ImageField(
        upload_to="users/profile_pictures/",
        blank=True,
        null=True
    )

    job_title = models.CharField(
        max_length=100,
        blank=True
    )

    rfid_tag = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    def __str__(self):
        return self.get_full_name() or self.username