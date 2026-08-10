from django.shortcuts import render, redirect
from .models import Contact, Blog
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages


def home(request):

    # Get the latest 3 blog posts
    blogs = Blog.objects.order_by("-created_at")[:3]

    # Handle contact form
    if request.method == "POST":

        first_name = request.POST.get("fname")
        last_name = request.POST.get("lname")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        # Save contact to database
        Contact.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            subject=subject,
            message=message,
        )

        # Send email
        send_mail(
            subject=f"FBEC contact: {subject}",
            message=f"""
New contact form submission

Name: {first_name} {last_name}

Email: {email}

Subject: {subject}

Message:
{message}
""",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[
                "adebayoolamilekan620@gmail.com"
            ],
            fail_silently=False,
        )

        messages.success(
            request,
            "Your message has been sent successfully"
        )

        return redirect("home")

    # Context must be outside the POST block
    context = {
        "blogs": blogs,
    }

    return render(request, "index.html", context)

