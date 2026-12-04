from urllib.parse import urlsplit

from settings.settings import settings

OIDC_SCOPES = {"openid", "profile", "email"}
SERVICE_SCOPES = {"events.read", "permissions.read", "users.read"}


def check_redirect_uri(uri: str) -> str:
    """https, or http on localhost (http anywhere with ALLOW_HTTP_REDIRECTS). No fragment. Custom mobile schemes
    aren't supported yet."""
    parts = urlsplit(uri)
    local = parts.hostname in ("localhost", "127.0.0.1")
    http_ok = parts.scheme == "http" and (local or settings.ALLOW_HTTP_REDIRECTS)
    if parts.scheme != "https" and not http_ok:
        if parts.scheme == "http":
            raise ValueError("redirect URIs must use https, or http on localhost (set ALLOW_HTTP_REDIRECTS=true "
                             "to allow http on other hosts)")
        raise ValueError("redirect URIs must use https or http")
    if parts.fragment or not parts.hostname:
        raise ValueError("redirect URIs need a host and can't have a fragment")
    return uri
