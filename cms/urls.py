from django.urls import path

from .views import (
    SiteMetaAPIView,
    HomePageAPIView,
    AboutPageAPIView,
    ServicesPageAPIView,
    CourseListAPIView,
    CourseDetailAPIView,
    CourseSearchAPIView,
    CareerPageAPIView,
    JobPositionListAPIView,
    JobPositionDetailAPIView,
    GalleryImageListAPIView,
    ProjectCaseStudyListAPIView,
    PartnerListAPIView,
    ContactSubmissionCreateAPIView,
    DemoRequestSubmissionCreateAPIView,
    AdmissionFormSubmissionCreateAPIView,
    InternshipApplicationSubmissionCreateAPIView,
)

urlpatterns = [
    # Content APIs
    path("site/meta/", SiteMetaAPIView.as_view(), name="site-meta"),
    path("pages/home/", HomePageAPIView.as_view(), name="home-page"),
    path("pages/about/", AboutPageAPIView.as_view(), name="about-page"),
    path("pages/services/", ServicesPageAPIView.as_view(), name="services-page"),

    # Course APIs
    path("courses/", CourseListAPIView.as_view(), name="course-list"),
    path("courses/search/", CourseSearchAPIView.as_view(), name="course-search"),
    path("courses/<slug:slug>/", CourseDetailAPIView.as_view(), name="course-detail"),

    # Career APIs
    path("careers/page/", CareerPageAPIView.as_view(), name="career-page"),
    path("careers/positions/", JobPositionListAPIView.as_view(), name="job-position-list"),
    path("careers/positions/<int:id>/", JobPositionDetailAPIView.as_view(), name="job-position-detail"),

    # Gallery APIs
    path("gallery/", GalleryImageListAPIView.as_view(), name="gallery-list"),
    path("projects/", ProjectCaseStudyListAPIView.as_view(), name="project-list"),
    path("partners/", PartnerListAPIView.as_view(), name="partner-list"),

    # Form APIs
    path("forms/contact/", ContactSubmissionCreateAPIView.as_view(), name="contact-form"),
    path("forms/demo-request/", DemoRequestSubmissionCreateAPIView.as_view(), name="demo-request-form"),
    path("forms/admission/", AdmissionFormSubmissionCreateAPIView.as_view(), name="admission-form"),
    path(
        "forms/internship-apply/<int:job_position>/",
        InternshipApplicationSubmissionCreateAPIView.as_view(),
        name="internship-apply-form",
    ),
]