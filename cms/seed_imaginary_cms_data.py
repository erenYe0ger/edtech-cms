# Save this file as cms/seed_imaginary_cms_data.py and run it from Django shell.
# It creates fully imaginary demo data for the CMS/admin.

from pathlib import Path
import io

from django.core.files.base import ContentFile
from django.db import transaction
from PIL import Image, ImageDraw

from cms.models import (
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


BASE_DIR = Path(__file__).resolve().parent.parent
DUMMY_DIR = BASE_DIR / "media" / "seed_dummy"
DUMMY_DIR.mkdir(parents=True, exist_ok=True)


def make_image_bytes(text: str, size=(800, 500)):
    img = Image.new("RGB", size, (240, 240, 245))
    draw = ImageDraw.Draw(img)
    draw.rectangle((20, 20, size[0] - 20, size[1] - 20), outline=(80, 80, 100), width=4)
    draw.text((40, 40), text, fill=(20, 20, 20))
    bio = io.BytesIO()
    img.save(bio, format="PNG")
    return bio.getvalue()


def make_pdf_bytes(title: str):
    # Minimal valid PDF bytes for admin/file upload usage
    content = f"""%PDF-1.4
1 0 obj
<< /Type /Catalog /Pages 2 0 R >>
endobj
2 0 obj
<< /Type /Pages /Kids [3 0 R] /Count 1 >>
endobj
3 0 obj
<< /Type /Page /Parent 2 0 R /MediaBox [0 0 300 144] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>
endobj
4 0 obj
<< /Length 58 >>
stream
BT
/F1 18 Tf
36 90 Td
({title}) Tj
ET
endstream
endobj
5 0 obj
<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>
endobj
xref
0 6
0000000000 65535 f 
0000000010 00000 n 
0000000063 00000 n 
0000000122 00000 n 
0000000251 00000 n 
0000000359 00000 n 
trailer
<< /Size 6 /Root 1 0 R >>
startxref
429
%%EOF"""
    return content.encode("latin-1", errors="ignore")


def image_file(name: str, label: str):
    return ContentFile(make_image_bytes(label), name=name)


def pdf_file(name: str, title: str):
    return ContentFile(make_pdf_bytes(title), name=name)


def clear_seed_data():
    InternshipApplicationSubmission.objects.all().delete()
    AdmissionFormSubmission.objects.all().delete()
    DemoRequestSubmission.objects.all().delete()
    ContactSubmission.objects.all().delete()
    CourseFAQ.objects.all().delete()
    CourseModule.objects.all().delete()
    Course.objects.all().delete()
    Instructor.objects.all().delete()
    JobPosition.objects.all().delete()
    GalleryImage.objects.all().delete()
    ProjectCaseStudy.objects.all().delete()
    Partner.objects.all().delete()
    CareerPage.objects.all().delete()
    ServicesPage.objects.all().delete()
    AboutPage.objects.all().delete()
    HomePage.objects.all().delete()
    SiteMeta.objects.all().delete()


@transaction.atomic
def seed():
    clear_seed_data()

    site = SiteMeta.objects.create(
        site_name="Aperture Jedi Academy",
        tagline="Train hard, debug harder, trust no portal",
        description="A totally imaginary academy for coders, wizards, rebels, detectives, and anyone who has ever touched cursed legacy code.",
        phone=["BAT-001", "OWL-404"],
        email="contact@aperturejediacademy.space",
        address="Sector 7 3/4, Cloud City Annex, Somewhere Beyond Canon",
        whatsapp="+000-PORTAL-42",
        social={
            "facebook": "https://holobook.invalid/aperturejediacademy",
            "twitter": "https://chirper.invalid/aperturejediacademy",
            "linkedin": "https://network.invalid/aperturejediacademy",
            "youtube": "https://holotube.invalid/aperturejediacademy",
            "instagram": "https://insta.invalid/aperturejediacademy",
        },
    )
    site.logo.save("site-logo.png", image_file("site-logo.png", "Aperture Jedi Academy Logo"), save=True)

    HomePage.objects.create(
        hero_title="Master Skills Across Broken Timelines",
        hero_subtitle="From spells to servers to suspiciously sentient AI",
        hero_description="Practical learning for heroes, sidekicks, antiheroes, and overworked interns.",
        hero_cta_primary={"text": "Enter the Academy", "link": "/courses"},
        hero_cta_secondary={"text": "Summon Support", "link": "/contact"},
        pillars=[
            {"title": "Hands-on Quests", "description": "Projects that feel real, minus the actual explosions."},
            {"title": "Legendary Mentors", "description": "Taught by people with tragic backstories and excellent resumes."},
            {"title": "Career Portals", "description": "Internships in castles, labs, and distant galaxies."},
        ],
        stats=[
            {"label": "Students Survived Finals", "value": "9,001"},
            {"label": "Courses in the Archive", "value": "42"},
            {"label": "Internships Across Universes", "value": "108"},
        ],
        featured_projects=[
            {"title": "Death Star UX Redesign", "slug": "death-star-ux-redesign"},
            {"title": "Daily Planet AI Newsroom", "slug": "daily-planet-ai-newsroom"},
            {"title": "Batcave Network Monitoring", "slug": "batcave-network-monitoring"},
        ],
        partners=[
            {"name": "Wayne Intergalactic"},
            {"name": "Stark Nebula Works"},
            {"name": "Shire Analytics Guild"},
        ],
    )

    about = AboutPage.objects.create(
        company_name="Aperture Jedi Academy",
        founded_year=2003,
        company_overview="Founded after a wizard school, a space rebellion, and a secret lab accidentally shared the same calendar invite.",
        company_mission="Help students become useful under pressure, whether the pressure is a deadline, a dragon, or production incidents.",
        company_vision="A future where every realm has one person who can both fix the server and defeat the villain monologue.",
        founder_name="Bruce Skywalker",
        founder_title="Headmaster of Applied Chaos",
        founder_bio="Part detective, part chosen one, part startup founder. Gives excellent advice and terrible sleep schedules.",
        timeline=[
            {"year": "2003", "event": "Academy founded after a portal mishap."},
            {"year": "2010", "event": "Launched first cross-universe internship fair."},
            {"year": "2018", "event": "Opened remote classes for students trapped in alternate timelines."},
            {"year": "2025", "event": "Expanded into AI, cyber defense, and enchanted deployment systems."},
        ],
    )
    about.founder_image.save("founder.png", image_file("founder.png", "Bruce Skywalker"), save=True)
    about.business_profile_pdf.save("business-profile.pdf", pdf_file("business-profile.pdf", "Aperture Jedi Academy Profile"), save=True)

    ServicesPage.objects.create(
        services=[
            {"title": "Cyber Defense Against the Dark Arts", "description": "Secure apps from bugs, hacks, curses, and interns with commit access."},
            {"title": "Jedi Product Leadership", "description": "Calm decision-making for teams under absurd pressure."},
            {"title": "Gotham Incident Consulting", "description": "Stabilize systems in high-chaos, low-sleep environments."},
        ],
        trainings=[
            {"name": "Potion-Driven Product Management"},
            {"name": "Lightsaber Conflict Resolution"},
            {"name": "Advanced Detective Debugging"},
        ],
        drt_open_school={
            "title": "Open School of Impossible Things",
            "description": "Flexible programs for students from castles, starships, dystopias, and hidden labs.",
        },
    )

    CareerPage.objects.create(
        page_title="Join the Fellowship",
        page_subtitle="Jobs for heroes, rogues, sidekicks, and emotionally complicated geniuses",
        description="Work on meaningful missions across fantasy kingdoms, mega-cities, and deeply questionable laboratories.",
        culture=[
            "Hybrid work across towers, caves, and command bridges",
            "No judgment for dramatic backstories",
            "Snacks unless the dragon got there first",
        ],
        benefits=[
            "Time-turner assisted deadlines",
            "Company broomstick on weekends",
            "Boss-fight recovery leave",
            "Discounted capes and enchanted stationery",
        ],
    )

    gandalf = Instructor.objects.create(
        name="Gandalf the Full Stack",
        title="Senior Wizard Engineer",
        experience="3,000 years",
        bio="Specializes in distributed systems, old wisdom, and showing up exactly when the architecture is collapsing.",
        email="gandalf@middleearth.stack",
        phone="STAFF-001",
        expertise=["Python", "System Design", "Cloud", "Ancient Debugging"],
    )
    gandalf.image.save("gandalf.png", image_file("gandalf.png", "Gandalf the Full Stack"), save=True)

    hermione = Instructor.objects.create(
        name="Hermione Debugger",
        title="Lead Knowledge Architect",
        experience="12 years",
        bio="Reads documentation before anyone else admits documentation exists.",
        email="hermione@library.ops",
        phone="OWL-404",
        expertise=["Backend", "Documentation", "Research", "Incident Response"],
    )
    hermione.image.save("hermione.png", image_file("hermione.png", "Hermione Debugger"), save=True)

    tony = Instructor.objects.create(
        name="Tony Stack",
        title="AI and Gadgetry Mentor",
        experience="15 years",
        bio="Builds things in labs, caves, and during deadline panic.",
        email="tony@arc.engineering",
        phone="ARC-777",
        expertise=["AI", "IoT", "Robotics", "Product Engineering"],
    )
    tony.image.save("tony.png", image_file("tony.png", "Tony Stack"), save=True)

    course = Course.objects.create(
        title="Defense Against Bad Code",
        category="Programming",
        level="Intermediate",
        duration="12 weeks",
        mode="Online + Owl Support",
        language="English",
        tagline="Write code so clean even villains respect the commit history.",
        short_description="A practical course on maintainable backend systems, debugging chaos, and surviving legacy projects.",
        description="Students learn clean architecture, debugging, APIs, authentication, testing, and deployment through increasingly cursed real-world scenarios.",
        instructor=hermione,
        price={"currency": "Credits", "amount": 499},
        highlights=["Hands-on projects", "Debugging drills", "API design", "Deployment training"],
        learning_outcomes=["Build maintainable apps", "Debug production issues", "Design REST APIs", "Write cleaner code"],
        requirements=["Basic Python", "Web fundamentals", "Emotional resilience"],
        career_opportunities=["Backend Developer", "API Engineer", "Technical Wizard", "Bug Exorcist"],
        students_enrolled=128,
        rating=4.8,
        reviews=64,
        certification="Order of the Clean Commit",
        featured=True,
    )
    course.image.save("defense-against-bad-code.png", image_file("defense-against-bad-code.png", "Defense Against Bad Code"), save=True)

    CourseModule.objects.bulk_create([
        CourseModule(
            course=course,
            title="The Chamber of Legacy Code",
            duration="2 weeks",
            topics=["Reading old code", "Refactoring safely", "Naming things"],
            description="Enter scary codebases and come out mostly okay.",
            learning_outcomes=["Understand legacy code", "Refactor confidently"],
            order=1,
        ),
        CourseModule(
            course=course,
            title="Prisoner of Production Bugs",
            duration="4 weeks",
            topics=["Logging", "Debugging", "Root cause analysis"],
            description="Find the real bug, not the dramatic decoy bug.",
            learning_outcomes=["Trace failures", "Fix issues systematically"],
            order=2,
        ),
        CourseModule(
            course=course,
            title="The Deathly Hallows of Deployment",
            duration="6 weeks",
            topics=["CI/CD", "Environment variables", "Server deployment"],
            description="Ship your app without summoning chaos.",
            learning_outcomes=["Deploy safely", "Manage environments", "Reduce production mistakes"],
            order=3,
        ),
    ])

    CourseFAQ.objects.bulk_create([
        CourseFAQ(course=course, question="Do I need magic before joining?", answer="No. Basic Python and one functioning brain cell are enough.", order=1),
        CourseFAQ(course=course, question="Will there be projects?", answer="Yes, and at least one will test your emotional stability.", order=2),
        CourseFAQ(course=course, question="Is certification included?", answer="Yes, unless you are temporarily transformed into a frog during finals.", order=3),
    ])

    job = JobPosition.objects.create(
        title="Junior Bug Hunter",
        department="Department of Digital Sorcery",
        location="Gotham Citadel - Hybrid",
        job_type="internship",
        experience="0-1 years",
        description="Help track bugs, test features, and survive meetings where senior engineers call things a small fix.",
        responsibilities=["Test features", "Report bugs", "Assist developers", "Write simple fixes"],
        qualifications=["Basic coding knowledge", "Curiosity", "Can read error messages without crying"],
        skills=["Python", "Git", "Testing", "Communication"],
        featured=True,
        status="open",
    )

    ContactSubmission.objects.create(
        name="Frodo Baggins",
        email="frodo@shire.quest",
        phone="RING-001",
        subject="Need training before accidental world-saving",
        message="Looking for a short course in resilience, teamwork, and carrying impossible responsibilities.",
        ip_address="127.0.0.1",
        notes="Seems sincere. Slightly overwhelmed.",
    )

    DemoRequestSubmission.objects.create(
        organization_name="Avengers Internship Initiative",
        contact_person="Nick Fury",
        email="fury@shield.command",
        phone="EYE-001",
        cohort_size="50",
        message="Need a live demo for leadership training, rapid decision-making, and managing dramatic teammates.",
        ip_address="127.0.0.1",
        status="new",
        notes="Potentially urgent. Building damage risk high.",
    )

    admission = AdmissionFormSubmission.objects.create(
        personal={"firstName": "Peter", "lastName": "Parker", "DOB": "2001-08-10", "gender": "Male", "bloodGroup": "O+", "nationality": "Multiversal"},
        contact={"email": "peter@queens.hero", "phone": "WEB-101", "alternatePhone": "MAY-001"},
        address={"line1": "20 Ingram Street", "line2": "Near Bugle Route", "city": "New York", "state": "Marvel State", "pincode": "10001"},
        family={"fatherName": "Richard Parker", "motherName": "Mary Parker", "parentPhone": "MAY-001", "occupation": "Classified", "income": "Depends on the reboot"},
        education={"board10": "Midtown Board", "year10": "2017", "percentage10": "92", "board12": "Midtown Board", "percentage12": "94", "stream": "Science"},
        preferences={"courseId": "defense-against-bad-code", "alternateCourse": "lightsaber-conflict-resolution", "startSession": "Fall 2026", "learningMode": "Hybrid"},
        additional={"hostelRequired": True, "transportRequired": False, "medicalConditions": "Occasional superhero injuries"},
        status="submitted",
        notes="Strong candidate. Secret identity vibes.",
        ip_address="127.0.0.1",
    )
    admission.documents.save("peter-application.pdf", pdf_file("peter-application.pdf", "Peter Parker Admission Documents"), save=True)

    internship = InternshipApplicationSubmission.objects.create(
        job_position=job,
        full_name="Bruce Skywalker",
        email="bruce@batcave.space",
        phone="BAT-777",
        college="Gotham Institute of Galactic Studies",
        degree="B.Tech in Vigilante Engineering",
        graduation_year="2026",
        cover_letter="I work well at night, prefer minimal supervision, and have extensive experience investigating suspicious systems.",
        portfolio_url="https://batcave.portfolio.invalid",
        status="reviewing",
        notes="Very intense. Strong resume. Probably rich.",
        ip_address="127.0.0.1",
    )
    internship.resume.save("bruce-resume.pdf", pdf_file("bruce-resume.pdf", "Bruce Skywalker Resume"), save=True)

    gallery1 = GalleryImage.objects.create(
        alt="Graduation ceremony with lightsabers",
        category="Events",
        year=2026,
        description="Students celebrating after surviving final deployment exams.",
        order=1,
    )
    gallery1.image.save("graduation-lightsabers.png", image_file("graduation-lightsabers.png", "Graduation with Lightsabers"), save=True)

    gallery2 = GalleryImage.objects.create(
        alt="Potion lab with laptops",
        category="Campus",
        year=2026,
        description="Blending magical chemistry with software debugging.",
        order=2,
    )
    gallery2.image.save("potion-lab-laptops.png", image_file("potion-lab-laptops.png", "Potion Lab with Laptops"), save=True)

    case_study = ProjectCaseStudy.objects.create(
        title="Death Star UX Redesign",
        summary="A redesign project to improve navigation, safety warnings, and employee morale in a moon-sized workplace.",
        description="This project reworked interface systems, emergency exits, and dashboard visibility across a large and emotionally unstable organization.",
        category="Design",
        year=2025,
        outcomes=["Reduced confusion by 73%", "Improved staff onboarding", "Fewer dramatic trench incidents"],
        location="Outer Rim",
    )
    case_study.image.save("death-star-ux.png", image_file("death-star-ux.png", "Death Star UX Redesign"), save=True)

    partner1 = Partner.objects.create(
        name="Wayne Intergalactic",
        website="https://wayne.intergalactic.invalid",
        description="Technology, infrastructure, and mysterious night funding.",
        order=1,
    )
    partner1.logo.save("wayne-intergalactic.png", image_file("wayne-intergalactic.png", "Wayne Intergalactic"), save=True)

    partner2 = Partner.objects.create(
        name="Stark Nebula Works",
        website="https://stark.nebula.invalid",
        description="Advanced gadgets, AI systems, and ego-powered innovation.",
        order=2,
    )
    partner2.logo.save("stark-nebula.png", image_file("stark-nebula.png", "Stark Nebula Works"), save=True)

    print("Imaginary CMS seed complete.")
    print(f"Course created: {course.title}")
    print(f"Job created: {job.title}")


if __name__ == "__main__":
    seed()
