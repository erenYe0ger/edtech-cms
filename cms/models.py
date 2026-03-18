from django.core.exceptions import ValidationError
from django.db import models
from django.utils.text import slugify
from django.utils import timezone


class SingletonMixin(models.Model):
    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        if not self.pk and self.__class__.objects.exists():
            raise ValidationError(f"Only one instance of {self.__class__.__name__} is allowed.")
        super().save(*args, **kwargs)


class SiteMeta(SingletonMixin):
    site_name = models.CharField(max_length=200)
    tagline = models.CharField(max_length=500)
    description = models.TextField()
    logo = models.ImageField(upload_to="site/")
    phone = models.JSONField(default=list, blank=True)
    email = models.EmailField()
    address = models.TextField()
    whatsapp = models.CharField(max_length=20)
    social = models.JSONField(default=dict, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.site_name


class HomePage(SingletonMixin):
    hero_title = models.CharField(max_length=300)
    hero_subtitle = models.CharField(max_length=200)
    hero_description = models.TextField()
    hero_cta_primary = models.JSONField(default=dict, blank=True)
    hero_cta_secondary = models.JSONField(default=dict, blank=True)
    pillars = models.JSONField(default=list, blank=True)
    stats = models.JSONField(default=list, blank=True)
    featured_projects = models.JSONField(default=list, blank=True)
    partners = models.JSONField(default=list, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Home Page"


class AboutPage(SingletonMixin):
    company_name = models.CharField(max_length=200)
    founded_year = models.IntegerField()
    company_overview = models.TextField()
    company_mission = models.TextField()
    company_vision = models.TextField()
    founder_name = models.CharField(max_length=200)
    founder_title = models.CharField(max_length=200)
    founder_bio = models.TextField()
    founder_image = models.ImageField(upload_to="about/founder/")
    timeline = models.JSONField(default=list, blank=True)
    business_profile_pdf = models.FileField(upload_to="about/business-profile/", blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "About Page"


class ServicesPage(SingletonMixin):
    services = models.JSONField(default=list, blank=True)
    trainings = models.JSONField(default=list, blank=True)
    drt_open_school = models.JSONField(default=dict, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Services Page"


class CareerPage(SingletonMixin):
    page_title = models.CharField(max_length=300)
    page_subtitle = models.CharField(max_length=500, blank=True)
    description = models.TextField()
    culture = models.JSONField(default=list, blank=True)
    benefits = models.JSONField(default=list, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Career Page"


class Instructor(models.Model):
    name = models.CharField(max_length=200)
    title = models.CharField(max_length=200)
    experience = models.CharField(max_length=200)
    bio = models.TextField(blank=True)
    image = models.ImageField(upload_to="instructors/")
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=15, blank=True)
    expertise = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Course(models.Model):
    title = models.CharField(max_length=300)
    slug = models.SlugField(unique=True, blank=True)
    category = models.CharField(max_length=100)
    level = models.CharField(max_length=100)
    duration = models.CharField(max_length=100)
    mode = models.CharField(max_length=200)
    language = models.CharField(max_length=200)
    tagline = models.CharField(max_length=500)
    short_description = models.CharField(max_length=1000)
    description = models.TextField()
    image = models.ImageField(upload_to="courses/")
    instructor = models.ForeignKey(Instructor, on_delete=models.CASCADE, related_name="courses")
    price = models.JSONField(default=dict, blank=True)
    highlights = models.JSONField(default=list, blank=True)
    learning_outcomes = models.JSONField(default=list, blank=True)
    requirements = models.JSONField(default=list, blank=True)
    career_opportunities = models.JSONField(default=list, blank=True)
    students_enrolled = models.IntegerField(default=0)
    rating = models.FloatField(default=0.0)
    reviews = models.IntegerField(default=0)
    certification = models.CharField(max_length=300, blank=True)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while Course.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class CourseModule(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="modules")
    title = models.CharField(max_length=300)
    duration = models.CharField(max_length=100)
    topics = models.JSONField(default=list, blank=True)
    description = models.TextField(blank=True)
    learning_outcomes = models.JSONField(default=list, blank=True)
    order = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order"]
        unique_together = ("course", "order")

    def __str__(self):
        return f"{self.course.title} - {self.title}"


class CourseFAQ(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="faqs")
    question = models.TextField()
    answer = models.TextField()
    order = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order"]
        unique_together = ("course", "order")

    def __str__(self):
        return f"{self.course.title} FAQ {self.order}"


class JobPosition(models.Model):
    JOB_TYPE_CHOICES = [
        ("full-time", "Full-time"),
        ("part-time", "Part-time"),
        ("internship", "Internship"),
    ]

    STATUS_CHOICES = [
        ("open", "Open"),
        ("closed", "Closed"),
    ]

    title = models.CharField(max_length=300)
    department = models.CharField(max_length=200)
    location = models.CharField(max_length=300)
    job_type = models.CharField(max_length=20, choices=JOB_TYPE_CHOICES)
    experience = models.CharField(max_length=200)
    description = models.TextField()
    responsibilities = models.JSONField(default=list, blank=True)
    qualifications = models.JSONField(default=list, blank=True)
    skills = models.JSONField(default=list, blank=True)
    featured = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="open")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class ContactSubmission(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    subject = models.CharField(max_length=300)
    message = models.TextField()
    ip_address = models.GenericIPAddressField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"


class DemoRequestSubmission(models.Model):
    STATUS_CHOICES = [
        ("new", "New"),
        ("contacted", "Contacted"),
        ("scheduled", "Scheduled"),
        ("closed", "Closed"),
    ]

    organization_name = models.CharField(max_length=300)
    contact_person = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    cohort_size = models.CharField(max_length=100)
    message = models.TextField(blank=True)
    ip_address = models.GenericIPAddressField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")
    notes = models.TextField(blank=True)

    def __str__(self):
        return self.organization_name


class AdmissionFormSubmission(models.Model):
    STATUS_CHOICES = [
        ("submitted", "Submitted"),
        ("verified", "Verified"),
        ("admitted", "Admitted"),
        ("rejected", "Rejected"),
    ]

    submission_id = models.CharField(max_length=50, unique=True, blank=True)
    personal = models.JSONField(default=dict, blank=True)
    contact = models.JSONField(default=dict, blank=True)
    address = models.JSONField(default=dict, blank=True)
    family = models.JSONField(default=dict, blank=True)
    education = models.JSONField(default=dict, blank=True)
    preferences = models.JSONField(default=dict, blank=True)
    additional = models.JSONField(default=dict, blank=True)
    documents = models.FileField(upload_to="admissions/documents/")
    submitted_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="submitted")
    notes = models.TextField(blank=True)
    ip_address = models.GenericIPAddressField()

    def save(self, *args, **kwargs):
        if not self.submission_id:
            year = timezone.now().year
            last = AdmissionFormSubmission.objects.filter(
                submission_id__startswith=f"ADM-{year}-"
            ).order_by("-id").first()

            next_number = 1
            if last and last.submission_id:
                try:
                    next_number = int(last.submission_id.split("-")[-1]) + 1
                except (ValueError, IndexError):
                    next_number = (last.id or 0) + 1

            self.submission_id = f"ADM-{year}-{next_number:03d}"

        super().save(*args, **kwargs)

    def __str__(self):
        return self.submission_id


class InternshipApplicationSubmission(models.Model):
    STATUS_CHOICES = [
        ("submitted", "Submitted"),
        ("reviewing", "Reviewing"),
        ("shortlisted", "Shortlisted"),
        ("rejected", "Rejected"),
    ]

    job_position = models.ForeignKey(
        JobPosition,
        on_delete=models.PROTECT,
        related_name="internship_applications",
    )
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    college = models.CharField(max_length=300)
    degree = models.CharField(max_length=200)
    graduation_year = models.CharField(max_length=4)
    cover_letter = models.TextField()
    portfolio_url = models.URLField(blank=True)
    resume = models.FileField(upload_to="internships/resumes/")
    submitted_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="submitted")
    notes = models.TextField(blank=True)
    ip_address = models.GenericIPAddressField()

    def __str__(self):
        return self.full_name


class GalleryImage(models.Model):
    image = models.ImageField(upload_to="gallery/%Y/%m/")
    alt = models.CharField(max_length=300)
    category = models.CharField(max_length=100)
    year = models.IntegerField(blank=True, null=True)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "-created_at"]

    def __str__(self):
        return self.alt


class ProjectCaseStudy(models.Model):
    title = models.CharField(max_length=300)
    slug = models.SlugField(unique=True, blank=True)
    summary = models.CharField(max_length=500)
    description = models.TextField()
    category = models.CharField(max_length=100)
    year = models.IntegerField()
    image = models.ImageField(upload_to="projects/")
    outcomes = models.JSONField(default=list, blank=True)
    location = models.CharField(max_length=300, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while ProjectCaseStudy.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class Partner(models.Model):
    name = models.CharField(max_length=300)
    logo = models.ImageField(upload_to="partners/")
    website = models.URLField(blank=True)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name