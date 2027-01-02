import hashlib
from pathlib import Path

from django.conf import settings

from .i18n import SUPPORTED_LANGUAGES, get_translations, resolve_language


def _compute_resume_url() -> str:
    for folder in ("static", "staticfiles"):
        candidate = Path(settings.BASE_DIR) / folder / "resume.pdf"
        if candidate.is_file():
            digest = hashlib.sha256(candidate.read_bytes()).hexdigest()[:8]
            return f"/static/resume.pdf?v={digest}"
    return "/static/resume.pdf"


_RESUME_URL = _compute_resume_url()


def i18n(request):
    lang = resolve_language(request)
    return {
        "lang": lang,
        "supported_languages": SUPPORTED_LANGUAGES,
        "t": get_translations(lang),
        "resume_url": _RESUME_URL,
    }
