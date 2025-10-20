"""Helper utilities: timestamp and hashing."""
from datetime import datetime
import hashlib


def now_iso() -> str:
    return datetime.utcnow().replace(microsecond=0).isoformat() + "Z"


def make_hash(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()
