from rest_framework import serializers

from .models import (
    SiteMeta,
    HomePage,
    AboutPage,
    ServicesPage,
    CareerPage,
    Instructor,
    Course,
    CourseModule,
    CourseFAQ,
    JobPosition,
    ContactSubmission,
    DemoRequestSubmission,
    AdmissionFormSubmission,
    InternshipApplicationSubmission,
    GalleryImage,
    ProjectCaseStudy,
    Partner,
)


class SiteMetaSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteMeta
        fields = "__all__"


class HomePageSerializer(serializers.ModelSerializer):
    class Meta:
        model = HomePage
        fields = "__all__"


class AboutPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutPage
        fields = "__all__"


class ServicesPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServicesPage
        fields = "__all__"


class CareerPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = CareerPage
        fields = "__all__"


class InstructorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instructor
        fields = "__all__"


class CourseModuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseModule
        fields = "__all__"


class CourseFAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseFAQ
        fields = "__all__"


class CourseListSerializer(serializers.ModelSerializer):
    instructor = InstructorSerializer(read_only=True)

    class Meta:
        model = Course
        fields = [
            "id",
            "title",
            "slug",
            "category",
            "level",
            "duration",
            "mode",
            "language",
            "tagline",
            "short_description",
            "image",
            "instructor",
            "price",
            "students_enrolled",
            "rating",
            "reviews",
            "certification",
            "featured",
            "created_at",
            "updated_at",
        ]


class CourseDetailSerializer(serializers.ModelSerializer):
    instructor = InstructorSerializer(read_only=True)
    modules = CourseModuleSerializer(many=True, read_only=True)
    faqs = CourseFAQSerializer(many=True, read_only=True)

    class Meta:
        model = Course
        fields = "__all__"


class JobPositionSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobPosition
        fields = "__all__"


class GalleryImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = GalleryImage
        fields = "__all__"


class ProjectCaseStudySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectCaseStudy
        fields = "__all__"


class PartnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Partner
        fields = "__all__"


class ContactSubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactSubmission
        fields = "__all__"
        read_only_fields = ("submitted_at", "read", "notes")


class DemoRequestSubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = DemoRequestSubmission
        fields = "__all__"
        read_only_fields = ("submitted_at", "read", "notes")


class PDFFileValidatorMixin:
    def validate_pdf(self, file):
        if not file:
            return file

        if not file.name.lower().endswith(".pdf"):
            raise serializers.ValidationError("Only PDF files are allowed.")

        if file.size > 5 * 1024 * 1024:
            raise serializers.ValidationError("File size must be 5MB or less.")

        if getattr(file, "content_type", None) and file.content_type != "application/pdf":
            raise serializers.ValidationError("Uploaded file must be a PDF.")

        return file


class AdmissionFormSubmissionSerializer(PDFFileValidatorMixin, serializers.ModelSerializer):
    class Meta:
        model = AdmissionFormSubmission
        fields = "__all__"
        read_only_fields = ("submission_id", "submitted_at", "updated_at", "notes")

    def validate_documents(self, value):
        return self.validate_pdf(value)


class InternshipApplicationSubmissionSerializer(PDFFileValidatorMixin, serializers.ModelSerializer):
    class Meta:
        model = InternshipApplicationSubmission
        fields = "__all__"
        read_only_fields = ("submitted_at", "notes", "status")

    def validate_resume(self, value):
        return self.validate_pdf(value)