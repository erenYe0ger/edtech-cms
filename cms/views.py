from django.db.models import Q
from rest_framework import generics
from rest_framework.pagination import PageNumberPagination
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import (
    SiteMeta,
    HomePage,
    AboutPage,
    ServicesPage,
    CareerPage,
    Course,
    JobPosition,
    GalleryImage,
    ProjectCaseStudy,
    Partner,
)
from .serializers import (
    SiteMetaSerializer,
    HomePageSerializer,
    AboutPageSerializer,
    ServicesPageSerializer,
    CareerPageSerializer,
    CourseListSerializer,
    CourseDetailSerializer,
    JobPositionSerializer,
    GalleryImageSerializer,
    ProjectCaseStudySerializer,
    PartnerSerializer,
    ContactSubmissionSerializer,
    DemoRequestSubmissionSerializer,
    AdmissionFormSubmissionSerializer,
    InternshipApplicationSubmissionSerializer,
)


class StandardResultsSetPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "limit"
    max_page_size = 100


# ---------- Content APIs ----------

class SiteMetaAPIView(APIView):
    def get(self, request):
        obj = SiteMeta.objects.first()
        serializer = SiteMetaSerializer(obj)
        return Response(serializer.data)


class HomePageAPIView(APIView):
    def get(self, request):
        obj = HomePage.objects.first()
        serializer = HomePageSerializer(obj)
        return Response(serializer.data)


class AboutPageAPIView(APIView):
    def get(self, request):
        obj = AboutPage.objects.first()
        serializer = AboutPageSerializer(obj)
        return Response(serializer.data)


class ServicesPageAPIView(APIView):
    def get(self, request):
        obj = ServicesPage.objects.first()
        serializer = ServicesPageSerializer(obj)
        return Response(serializer.data)


# ---------- Course APIs ----------

class CourseListAPIView(generics.ListAPIView):
    serializer_class = CourseListSerializer
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        queryset = Course.objects.select_related("instructor").all().order_by("-created_at")

        category = self.request.query_params.get("category")
        level = self.request.query_params.get("level")
        featured = self.request.query_params.get("featured")

        if category:
            queryset = queryset.filter(category__iexact=category)

        if level:
            queryset = queryset.filter(level__iexact=level)

        if featured is not None:
            if featured.lower() in ["true", "1", "yes"]:
                queryset = queryset.filter(featured=True)
            elif featured.lower() in ["false", "0", "no"]:
                queryset = queryset.filter(featured=False)

        return queryset


class CourseDetailAPIView(generics.RetrieveAPIView):
    queryset = Course.objects.select_related("instructor").prefetch_related("modules", "faqs")
    serializer_class = CourseDetailSerializer
    lookup_field = "slug"


class CourseSearchAPIView(generics.ListAPIView):
    serializer_class = CourseListSerializer
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        q = self.request.query_params.get("q", "").strip()
        queryset = Course.objects.select_related("instructor").all().order_by("-created_at")

        if q:
            queryset = queryset.filter(
                Q(title__icontains=q)
                | Q(tagline__icontains=q)
                | Q(short_description__icontains=q)
                | Q(description__icontains=q)
                | Q(category__icontains=q)
                | Q(level__icontains=q)
            )

        return queryset


# ---------- Career APIs ----------

class CareerPageAPIView(APIView):
    def get(self, request):
        obj = CareerPage.objects.first()
        serializer = CareerPageSerializer(obj)
        return Response(serializer.data)


class JobPositionListAPIView(generics.ListAPIView):
    serializer_class = JobPositionSerializer
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        queryset = JobPosition.objects.all().order_by("-created_at")

        job_type = self.request.query_params.get("job_type")
        department = self.request.query_params.get("department")
        status = self.request.query_params.get("status")
        featured = self.request.query_params.get("featured")

        if job_type:
            queryset = queryset.filter(job_type__iexact=job_type)

        if department:
            queryset = queryset.filter(department__iexact=department)

        if status:
            queryset = queryset.filter(status__iexact=status)

        if featured is not None:
            if featured.lower() in ["true", "1", "yes"]:
                queryset = queryset.filter(featured=True)
            elif featured.lower() in ["false", "0", "no"]:
                queryset = queryset.filter(featured=False)

        return queryset


class JobPositionDetailAPIView(generics.RetrieveAPIView):
    queryset = JobPosition.objects.all()
    serializer_class = JobPositionSerializer
    lookup_field = "id"


# ---------- Gallery APIs ----------

class GalleryImageListAPIView(generics.ListAPIView):
    serializer_class = GalleryImageSerializer
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        queryset = GalleryImage.objects.all().order_by("order", "-created_at")
        category = self.request.query_params.get("category")

        if category:
            queryset = queryset.filter(category__iexact=category)

        return queryset


class ProjectCaseStudyListAPIView(generics.ListAPIView):
    serializer_class = ProjectCaseStudySerializer
    pagination_class = StandardResultsSetPagination
    queryset = ProjectCaseStudy.objects.all().order_by("-created_at")


class PartnerListAPIView(generics.ListAPIView):
    serializer_class = PartnerSerializer
    queryset = Partner.objects.all().order_by("order", "name")


# ---------- Form APIs ----------

class ContactSubmissionCreateAPIView(generics.CreateAPIView):
    serializer_class = ContactSubmissionSerializer

    def perform_create(self, serializer):
        ip = self.request.META.get("REMOTE_ADDR")
        serializer.save(ip_address=ip)


class DemoRequestSubmissionCreateAPIView(generics.CreateAPIView):
    serializer_class = DemoRequestSubmissionSerializer

    def perform_create(self, serializer):
        ip = self.request.META.get("REMOTE_ADDR")
        serializer.save(ip_address=ip)


class AdmissionFormSubmissionCreateAPIView(generics.CreateAPIView):
    serializer_class = AdmissionFormSubmissionSerializer
    parser_classes = [MultiPartParser, FormParser]

    def perform_create(self, serializer):
        ip = self.request.META.get("REMOTE_ADDR")
        serializer.save(ip_address=ip)


class InternshipApplicationSubmissionCreateAPIView(generics.CreateAPIView):
    serializer_class = InternshipApplicationSubmissionSerializer
    parser_classes = [MultiPartParser, FormParser]

    def perform_create(self, serializer):
        ip = self.request.META.get("REMOTE_ADDR")
        job_position_id = self.kwargs.get("job_position")
        serializer.save(ip_address=ip, job_position_id=job_position_id)