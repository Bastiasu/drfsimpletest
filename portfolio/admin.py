from django.contrib import admin
from .models import Project, ContactMessage


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
	list_display = ("title", "date", "url")
	search_fields = ("title", "description")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
	list_display = ("name", "email", "created_at")
	list_filter = ("created_at",)
	search_fields = ("name", "email", "message")
	readonly_fields = ("created_at",)

