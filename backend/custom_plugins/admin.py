from django.contrib import admin
from .models import (
    GalleryImage,
    ContactSubmission,
    FAQItem,
)


class GalleryImageInline(admin.TabularInline):
    model = GalleryImage
    extra = 1


class FAQItemInline(admin.TabularInline):
    model = FAQItem
    extra = 1


@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ["name", "email", "subject", "created_at", "is_read"]
    list_filter = ["is_read", "created_at"]
    search_fields = ["name", "email", "subject", "message"]
    date_hierarchy = "created_at"
    readonly_fields = [
        "name",
        "email",
        "phone",
        "company",
        "subject",
        "message",
        "created_at",
    ]

    actions = ["mark_as_read", "mark_as_unread"]

    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)

    mark_as_read.short_description = "Mark selected as read"

    def mark_as_unread(self, request, queryset):
        queryset.update(is_read=False)

    mark_as_unread.short_description = "Mark selected as unread"
