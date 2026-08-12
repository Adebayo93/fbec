
from django.shortcuts import render, redirect
from .models import Contact, Blog
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from django.core.paginator import Paginator


def home(request):

    blogs = Blog.objects.order_by("-created_at")[:3]

    if request.method == "POST":

        first_name = request.POST.get("fname")
        last_name = request.POST.get("lname")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        
        Contact.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            subject=subject,
            message=message,
        )

        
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
            recipient_list=["adebayoolamilekan620@gmail.com"],
            fail_silently=False,
        )

        messages.success(
            request,
            "Your message has been sent successfully"
        )

        return redirect("home")

    context = {
        "blogs": blogs,
    }

    return render(request, "index.html", context)


def blog_list(request):

    
    blogs = Blog.objects.order_by("-created_at")

    paginator = Paginator(blogs, 3)  

    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "blogs": page_obj,
        "page_obj": page_obj,
    }

    return render(request, "blog_list.html", context)



