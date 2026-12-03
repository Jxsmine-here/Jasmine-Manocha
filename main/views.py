from django.conf import settings
from django.contrib import messages
from django.contrib.staticfiles import finders
from django.core.mail import send_mail
from django.http import FileResponse, Http404
from django.shortcuts import redirect, render
from django.urls import reverse

from . import data
from .forms import ContactForm


def _notify(msg):
    """Optional email notification; never blocks or breaks saving."""
    if not settings.CONTACT_NOTIFY_EMAIL:
        return
    try:
        send_mail(
            f"[Portfolio] {msg.subject}",
            f"From: {msg.name} <{msg.email}>\n\n{msg.message}",
            None,
            [settings.CONTACT_NOTIFY_EMAIL],
            fail_silently=True,
        )
    except Exception:
        pass


def index(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            if form.cleaned_data.get("website"):  # honeypot tripped: pretend success, save nothing
                messages.success(request, "Thanks! Your message has been sent.")
                return redirect(reverse("main:index") + "#contact")
            msg = form.save()
            _notify(msg)
            messages.success(request, "Thank you! Your message has been sent. I'll get back to you soon.")
            return redirect(reverse("main:index") + "#contact")  # POST/Redirect/GET
        messages.error(request, "Please correct the highlighted fields and try again.")
    else:
        form = ContactForm()
    return render(request, "main/index.html", {"form": form, **data.CONTEXT})


def download_resume(request):
    path = finders.find("main/files/resume.pdf")
    if not path:
        raise Http404("Resume not found. Place your PDF at main/static/main/files/resume.pdf")
    return FileResponse(open(path, "rb"), as_attachment=True, filename="Jasmine_Manocha_Resume.pdf")
