import csv

from django.contrib import admin, messages
from django.http import HttpResponse
from django.utils.html import format_html

from .models import (
    AboutPage,
    AdmissionFormSubmission,
    CareerPage,
    ContactSubmission,
    Course,
    CourseFAQ,
    CourseModule,
    DemoRequestSubmission,
    GalleryImage,
    HomePage,
    Instructor,
    InternshipApplicationSubmission,
    JobPosition,
    Partner,
    ProjectCaseStudy,
    ServicesPage,
    SiteMeta,
)


def export_to_csv(modeladmin, request, queryset):
    model = modeladmin.model
    meta = model._meta
    field_names = [field.name for field in meta.fields]

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = f'attachment; filename="{meta.model_name}.csv"'

    writer = csv.writer(response)
    writer.writerow(field_names)

    for obj in queryset:
        row = []
        for field in field_names:
            value = getattr(obj, field)
            row.append(value)
        writer.writerow(row)

    return response


export_to_csv.short_description = "Export selected items to CSV"


@admin.action(description="Mark selected contact submissions as read")
def mark_contact_as_read(modeladmin, request, queryset):
    updated = queryset.update(read=True)
    modeladmin.message_user(request, f"{updated} contact submission(s) marked as read.", messages.SUCCESS)


@admin.action(description="Mark selected demo requests as read")
def mark_demo_as_read(modeladmin, request, queryset):
    updated = queryset.update(read=True)
    modeladmin.message_user(request, f"{updated} demo request(s) marked as read.", messages.SUCCESS)


class SingletonAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not self.model.objects.exists()


@admin.register(SiteMeta)
class SiteMetaAdmin(SingletonAdmin):
    list_display = ("site_name", "email", "whatsapp", "updated_at", "logo_preview")
    readonly_fields = ("updated_at", "logo_preview")
    search_fields = ("site_name", "email", "whatsapp")

    def logo_preview(self, obj):
        if obj.logo:
            return format_html('<img src="{}" width="80" height="80" style="object-fit:cover;border-radius:6px;" />', obj.logo.url)
        return "-"
    logo_preview.short_description = "Logo Preview"


@admin.register(HomePage)
class HomePageAdmin(SingletonAdmin):
    list_display = ("hero_title", "updated_at")
    readonly_fields = ("updated_at",)


@admin.register(AboutPage)
class AboutPageAdmin(SingletonAdmin):
    list_display = ("company_name", "founded_year", "updated_at", "founder_image_preview")
    readonly_fields = ("updated_at", "founder_image_preview")
    search_fields = ("company_name", "founder_name", "founder_title")

    def founder_image_preview(self, obj):
        if obj.founder_image:
            return format_html('<img src="{}" width="80" height="80" style="object-fit:cover;border-radius:6px;" />', obj.founder_image.url)
        return "-"
    founder_image_preview.short_description = "Founder Preview"


@admin.register(ServicesPage)
class ServicesPageAdmin(SingletonAdmin):
    list_display = ("id", "updated_at")
    readonly_fields = ("updated_at",)


@admin.register(CareerPage)
class CareerPageAdmin(SingletonAdmin):
    list_display = ("page_title", "updated_at")
    readonly_fields = ("updated_at",)
    search_fields = ("page_title",)


@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ("name", "title", "experience", "email", "phone", "created_at", "image_preview")
    search_fields = ("name", "title", "experience", "email", "phone")
    readonly_fields = ("created_at", "updated_at", "image_preview")
    list_filter = ("created_at",)

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="60" height="60" style="object-fit:cover;border-radius:6px;" />', obj.image.url)
        return "-"
    image_preview.short_description = "Image"


class CourseModuleInline(admin.TabularInline):
    model = CourseModule
    extra = 1
    fields = ("title", "duration", "order", "topics", "description", "learning_outcomes")
    ordering = ("order",)


class CourseFAQInline(admin.TabularInline):
    model = CourseFAQ
    extra = 1
    fields = ("question", "answer", "order")
    ordering = ("order",)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "level",
        "duration",
        "instructor",
        "featured",
        "students_enrolled",
        "rating",
        "created_at",
        "image_preview",
    )
    list_filter = ("category", "level", "featured", "created_at")
    search_fields = ("title", "slug", "category", "level", "tagline", "short_description")
    readonly_fields = ("created_at", "updated_at", "slug", "image_preview")
    inlines = [CourseModuleInline, CourseFAQInline]

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="80" height="50" style="object-fit:cover;border-radius:6px;" />', obj.image.url)
        return "-"
    image_preview.short_description = "Image"


@admin.register(CourseModule)
class CourseModuleAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "duration", "order", "created_at")
    list_filter = ("course",)
    search_fields = ("title", "course__title")
    readonly_fields = ("created_at", "updated_at")
    ordering = ("course", "order")


@admin.register(CourseFAQ)
class CourseFAQAdmin(admin.ModelAdmin):
    list_display = ("course", "order", "question", "created_at")
    list_filter = ("course",)
    search_fields = ("course__title", "question", "answer")
    readonly_fields = ("created_at", "updated_at")
    ordering = ("course", "order")


@admin.register(JobPosition)
class JobPositionAdmin(admin.ModelAdmin):
    list_display = ("title", "department", "location", "job_type", "status", "featured", "created_at")
    list_filter = ("status", "job_type", "department", "featured", "created_at")
    search_fields = ("title", "department", "location", "experience", "description")
    readonly_fields = ("created_at", "updated_at")


@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone", "subject", "read", "submitted_at")
    list_filter = ("read", "submitted_at")
    search_fields = ("name", "email", "phone", "subject", "message")
    readonly_fields = ("submitted_at",)
    actions = [mark_contact_as_read, export_to_csv]


@admin.register(DemoRequestSubmission)
class DemoRequestSubmissionAdmin(admin.ModelAdmin):
    list_display = ("organization_name", "contact_person", "email", "phone", "status", "read", "submitted_at")
    list_filter = ("status", "read", "submitted_at")
    search_fields = ("organization_name", "contact_person", "email", "phone", "message")
    readonly_fields = ("submitted_at",)
    actions = [mark_demo_as_read, export_to_csv]


@admin.register(AdmissionFormSubmission)
class AdmissionFormSubmissionAdmin(admin.ModelAdmin):
    list_display = ("submission_id", "status", "submitted_at", "updated_at", "ip_address")
    list_filter = ("status", "submitted_at", "updated_at")
    search_fields = ("submission_id", "notes", "ip_address")
    readonly_fields = ("submission_id", "submitted_at", "updated_at")
    actions = [export_to_csv]


@admin.register(InternshipApplicationSubmission)
class InternshipApplicationSubmissionAdmin(admin.ModelAdmin):
    list_display = ("full_name", "job_position", "email", "phone", "college", "status", "submitted_at")
    list_filter = ("status", "job_position", "submitted_at")
    search_fields = ("full_name", "email", "phone", "college", "degree")
    readonly_fields = ("submitted_at",)
    actions = [export_to_csv]


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ("alt", "category", "year", "order", "created_at", "image_preview")
    list_filter = ("category", "year", "created_at")
    search_fields = ("alt", "category", "description")
    readonly_fields = ("created_at", "image_preview")
    ordering = ("order", "-created_at")

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="80" height="60" style="object-fit:cover;border-radius:6px;" />', obj.image.url)
        return "-"
    image_preview.short_description = "Preview"


@admin.register(ProjectCaseStudy)
class ProjectCaseStudyAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "year", "location", "created_at", "image_preview")
    list_filter = ("category", "year", "created_at")
    search_fields = ("title", "slug", "summary", "description", "category", "location")
    readonly_fields = ("slug", "created_at", "updated_at", "image_preview")

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="80" height="60" style="object-fit:cover;border-radius:6px;" />', obj.image.url)
        return "-"
    image_preview.short_description = "Preview"


@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ("name", "website", "order", "created_at", "logo_preview")
    search_fields = ("name", "website", "description")
    readonly_fields = ("created_at", "logo_preview")
    ordering = ("order", "name")

    def logo_preview(self, obj):
        if obj.logo:
            return format_html('<img src="{}" width="80" height="60" style="object-fit:contain;border-radius:6px;" />', obj.logo.url)
        return "-"
    logo_preview.short_description = "Logo Preview"