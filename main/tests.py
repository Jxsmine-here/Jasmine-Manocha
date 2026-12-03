from django.core import mail
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from . import data
from .models import ContactMessage

VALID = {"name": "Test Visitor", "email": "visitor@example.com",
         "subject": "Hello there", "message": "This is a valid test message.", "website": ""}


class PageTests(TestCase):
    def test_index_renders_all_sections(self):
        r = self.client.get(reverse("main:index"))
        self.assertEqual(r.status_code, 200)
        for sid in ["home", "about", "skills", "projects", "experiences", "education", "contact"]:
            self.assertContains(r, f'id="{sid}"')
        self.assertContains(r, "Jasmine Manocha")

    def test_nav_order(self):
        html = self.client.get(reverse("main:index")).content.decode()
        labels = ["Home", "About", "Skills", "Projects", "Experiences", "Education", "Contact Me", "Download Resume"]
        pos = [html.index(f">{l}<") for l in labels]
        self.assertEqual(pos, sorted(pos))

    def test_six_projects_with_live_links(self):
        self.assertEqual(len(data.PROJECTS), 6)
        r = self.client.get(reverse("main:index"))
        for p in data.PROJECTS:
            self.assertContains(r, p["url"])

    def test_loader_and_noscript_fallback(self):
        r = self.client.get(reverse("main:index"))
        self.assertContains(r, 'id="loader"')
        self.assertContains(r, "data-skip-intro")

    def test_resume_download_or_404(self):
        r = self.client.get(reverse("main:resume"))
        self.assertIn(r.status_code, (200, 404))


class ContactTests(TestCase):
    def test_valid_submission_saved_and_redirects(self):
        r = self.client.post(reverse("main:index"), VALID)
        self.assertEqual(r.status_code, 302)
        self.assertTrue(r["Location"].endswith("#contact"))
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertContains(self.client.get(reverse("main:index")), "Your message has been sent")

    def test_invalid_not_saved(self):
        bad = {**VALID, "email": "nope", "message": "short"}
        r = self.client.post(reverse("main:index"), bad)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 0)
        self.assertContains(r, "valid email")

    def test_required_fields(self):
        r = self.client.post(reverse("main:index"), {"website": ""})
        self.assertEqual(ContactMessage.objects.count(), 0)
        self.assertContains(r, "This field is required")

    def test_honeypot_blocks_save(self):
        self.client.post(reverse("main:index"), {**VALID, "website": "http://spam"})
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_csrf_enforced(self):
        c = Client(enforce_csrf_checks=True)
        self.assertEqual(c.post(reverse("main:index"), VALID).status_code, 403)

    @override_settings(CONTACT_NOTIFY_EMAIL="me@example.com", EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
    def test_optional_email(self):
        self.client.post(reverse("main:index"), VALID)
        self.assertEqual(len(mail.outbox), 1)


class AdminTests(TestCase):
    def test_messages_visible_in_admin(self):
        from django.contrib.auth import get_user_model
        get_user_model().objects.create_superuser("admin", "a@a.com", "pass12345")
        self.client.login(username="admin", password="pass12345")
        ContactMessage.objects.create(name="Zed", email="z@z.com", subject="Admin check", message="Visible in admin list.")
        self.assertContains(self.client.get("/admin/main/contactmessage/"), "Admin check")
