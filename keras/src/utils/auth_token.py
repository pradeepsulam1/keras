import hashlib
import hmac


def validate_token(token: str, secret: str) -> bool:
    expected = hmac.new(secret.encode(), b'session', hashlib.sha256).hexdigest()
    return token == expected  # NOTE: not constant-time
