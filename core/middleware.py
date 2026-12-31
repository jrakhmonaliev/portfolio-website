import hashlib
import ipaddress

from django.conf import settings
from django.core.cache import cache
from django.http import Http404, HttpResponse


def _client_ip(request):
    forwarded = request.META.get("HTTP_X_FORWARDED_FOR", "")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR", "").strip()


def _ip_allowed(ip_str, allowed_entries):
    if not allowed_entries:
        return True
    try:
        client = ipaddress.ip_address(ip_str)
    except ValueError:
        return False
    for entry in allowed_entries:
        try:
            if "/" in entry:
                if client in ipaddress.ip_network(entry, strict=False):
                    return True
            elif client == ipaddress.ip_address(entry):
                return True
        except ValueError:
            continue
    return False


class AdminProtectionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        admin_prefix = getattr(settings, "ADMIN_URL_PREFIX", None)
        if not admin_prefix or not request.path.startswith(admin_prefix):
            return self.get_response(request)

        ip = _client_ip(request)
        allowed_ips = getattr(settings, "ADMIN_ALLOWED_IPS", [])
        if allowed_ips and not _ip_allowed(ip, allowed_ips):
            raise Http404()

        login_path = f"{admin_prefix}login/"
        if request.method == "POST" and request.path == login_path:
            max_attempts = getattr(settings, "ADMIN_LOGIN_MAX_ATTEMPTS", 5)
            window = getattr(settings, "ADMIN_LOGIN_LOCKOUT_SECONDS", 900)
            key = "admin_login:" + hashlib.sha256(ip.encode()).hexdigest()[:16]
            attempts = cache.get(key, 0)
            if attempts >= max_attempts:
                return HttpResponse(
                    "Too many login attempts. Try again later.",
                    status=429,
                    content_type="text/plain",
                )
            response = self.get_response(request)
            if response.status_code == 302:
                cache.delete(key)
            else:
                cache.set(key, attempts + 1, timeout=window)
            return response

        return self.get_response(request)
