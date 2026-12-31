from django.shortcuts import render

from blog.models import Post
from .data import CERTIFICATIONS, EDUCATION, EXPERIENCE, PROJECTS, SKILLS


def home(request):
    latest_posts = Post.objects.filter(is_published=True)[:3]
    context = {
        "featured_projects": PROJECTS[:3],
        "latest_posts": latest_posts,
        "experience": EXPERIENCE,
        "education": EDUCATION,
        "skills": SKILLS,
    }
    return render(request, "core/home.html", context)


def projects(request):
    return render(request, "core/projects.html", {"projects": PROJECTS})


def about(request):
    context = {
        "experience": EXPERIENCE,
        "skills": SKILLS,
        "education": EDUCATION,
        "certifications": CERTIFICATIONS,
    }
    return render(request, "core/about.html", context)
