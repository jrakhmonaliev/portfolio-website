from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme

from blog.models import Post
from .data import get_portfolio_data
from .i18n import (
    DEFAULT_LANGUAGE,
    LANGUAGE_COOKIE_NAME,
    SUPPORTED_LANGUAGES,
    resolve_language,
)


def set_language(request, lang_code):
    lang = lang_code.lower() if lang_code.lower() in SUPPORTED_LANGUAGES else DEFAULT_LANGUAGE
    next_url = request.GET.get("next") or request.META.get("HTTP_REFERER") or "/"
    if not url_has_allowed_host_and_scheme(
        url=next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        next_url = "/"
    response = redirect(next_url)
    response.set_cookie(
        LANGUAGE_COOKIE_NAME,
        lang,
        max_age=365 * 24 * 60 * 60,
        samesite="Lax",
    )
    return response


def home(request):
    lang = resolve_language(request)
    data = get_portfolio_data(lang)
    latest_posts = Post.objects.filter(is_published=True)[:3]
    context = {
        "featured_projects": data["projects"][:3],
        "latest_posts": latest_posts,
        "experience": data["experience"],
        "education": data["education"],
        "skills": data["skills"],
    }
    return render(request, "core/home.html", context)


def projects(request):
    lang = resolve_language(request)
    data = get_portfolio_data(lang)
    return render(request, "core/projects.html", {"projects": data["projects"]})


def about(request):
    lang = resolve_language(request)
    data = get_portfolio_data(lang)
    context = {
        "experience": data["experience"],
        "skills": data["skills"],
        "education": data["education"],
        "certifications": data["certifications"],
    }
    return render(request, "core/about.html", context)
