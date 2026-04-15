import secrets
from datetime import datetime, timedelta, timezone

from services.runtime_config_service import get_runtime_value

ADMIN_TOKENS = {}


def _now():
    return datetime.now(timezone.utc)


def _cleanup_expired_tokens():
    now = _now()
    expired = [token for token, meta in ADMIN_TOKENS.items() if meta["expires_at"] <= now]
    for token in expired:
        ADMIN_TOKENS.pop(token, None)


def get_admin_username():
    return get_runtime_value("APP_ADMIN_USERNAME", "venu")


def get_admin_password():
    return get_runtime_value("APP_ADMIN_PASSWORD", "venu@2026")


def login_admin(username, password):
    _cleanup_expired_tokens()

    if username != get_admin_username() or password != get_admin_password():
        return None

    token = secrets.token_urlsafe(32)
    ADMIN_TOKENS[token] = {
        "username": username,
        "expires_at": _now() + timedelta(hours=8),
    }
    return token


def validate_admin_token(token):
    _cleanup_expired_tokens()
    return token in ADMIN_TOKENS