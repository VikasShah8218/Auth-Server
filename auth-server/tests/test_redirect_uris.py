import pytest

from app.clients.utils import check_redirect_uri
from settings.settings import settings

LAN = "http://192.168.1.20:8080/callback"


@pytest.mark.parametrize("uri", ["https://nvr.example.com/cb", "http://localhost:5173/cb", "http://127.0.0.1:53682/callback"])
def test_always_allowed(uri):
    assert check_redirect_uri(uri) == uri


def test_http_on_lan_refused_by_default(monkeypatch):
    monkeypatch.setattr(settings, "ALLOW_HTTP_REDIRECTS", False)
    with pytest.raises(ValueError, match="ALLOW_HTTP_REDIRECTS"):
        check_redirect_uri(LAN)


def test_http_on_lan_allowed_when_enabled(monkeypatch):
    monkeypatch.setattr(settings, "ALLOW_HTTP_REDIRECTS", True)
    assert check_redirect_uri(LAN) == LAN


@pytest.mark.parametrize("uri", ["ftp://host/cb", "javascript:alert(1)", "http://192.168.1.20/cb#frag"])
def test_other_rules_still_apply(monkeypatch, uri):
    monkeypatch.setattr(settings, "ALLOW_HTTP_REDIRECTS", True)
    with pytest.raises(ValueError):
        check_redirect_uri(uri)
