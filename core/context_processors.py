from .i18n import SUPPORTED_LANGUAGES, get_translations, resolve_language


def i18n(request):
    lang = resolve_language(request)
    return {
        "lang": lang,
        "supported_languages": SUPPORTED_LANGUAGES,
        "t": get_translations(lang),
    }
