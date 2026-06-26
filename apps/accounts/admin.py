from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    list_display = (
        "username",
        "first_name",
        "last_name",
        "email",
        "employee_number",
        "phone",
        "job_title",
        "is_staff",
        "is_active",
    )

    search_fields = (
        "username",
        "first_name",
        "last_name",
        "email",
        "employee_number",
        "phone",
    )

    list_filter = (
        "is_staff",
        "is_active",
        "is_superuser",
    )

    fieldsets = UserAdmin.fieldsets + (
        (
            "Enterprise Information",
            {
                "fields": (
                    "employee_number",
                    "phone",
                    "job_title",
                    "rfid_tag",
                    "profile_picture",
                )
            },
        ),
    )