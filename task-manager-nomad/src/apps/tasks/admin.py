from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "status",
        "priority",
        "owner",
        "assignee",
        "due_date",
        "created_at",
    )
    list_filter = ("status", "priority", "created_at", "due_date")
    search_fields = ("title", "description", "owner__username", "assignee__username")
    ordering = ("-created_at",)
