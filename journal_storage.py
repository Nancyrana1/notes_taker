# """Tiny local file store for journal entries (no cloud; stays on this machine)."""

# from __future__ import annotations

# import json
# from datetime import datetime
# from pathlib import Path
# from uuid import uuid4

# _MAX_ENTRIES = 400

# _DIR = Path(__file__).resolve().parent / "data"
# _LEGACY_FILE = _DIR / "journal_entries.json"
# _USERS_DIR = _DIR / "journal_entries"


# def _ensure_dir() -> None:
#     _DIR.mkdir(parents=True, exist_ok=True)


# def _safe_user_id(user_id: str) -> str:
#     user_id = (user_id or "").strip()
#     if not user_id:
#         return "anonymous"
#     # keep filenames safe/cross-platform: only allow a small character set
#     cleaned = []
#     for ch in user_id:
#         if ch.isalnum() or ch in ("-", "_", "."):
#             cleaned.append(ch)
#         else:
#             cleaned.append("_")
#     return "".join(cleaned)[:80] or "anonymous"


# def _user_file(user_id: str) -> Path:
#     _ensure_dir()
#     _USERS_DIR.mkdir(parents=True, exist_ok=True)
#     return _USERS_DIR / f"{_safe_user_id(user_id)}.json"


# def load_entries(user_id: str = "default") -> list[dict]:
#     # Backward compatibility: if someone still uses the old single file,
#     # read it for the "default" user (but we no longer write to it).
#     if user_id == "default" and _LEGACY_FILE.is_file():
#         try:
#             raw = _LEGACY_FILE.read_text(encoding="utf-8")
#             data = json.loads(raw)
#             return data if isinstance(data, list) else []
#         except (json.JSONDecodeError, OSError):
#             return []

#     f = _user_file(user_id)
#     if not f.is_file():
#         return []
#     try:
#         raw = f.read_text(encoding="utf-8")
#         data = json.loads(raw)
#         return data if isinstance(data, list) else []
#     except (json.JSONDecodeError, OSError):
#         return []


# def save_entry(user_id: str, text: str) -> None:
#     text = (text or "").strip()
#     if not text:
#         return
#     entries = load_entries(user_id=user_id)
#     entries.insert(
#         0,
#         {
#             "id": uuid4().hex,
#             "ts": datetime.now().isoformat(timespec="seconds"),
#             "text": text,
#         },
#     )
#     entries = entries[:_MAX_ENTRIES]
#     _user_file(user_id).write_text(
#         json.dumps(entries, indent=2, ensure_ascii=False), encoding="utf-8"
#     )


# def delete_entry(user_id: str, entry_id: str) -> bool:
#     entry_id = (entry_id or "").strip()
#     if not entry_id:
#         return False
#     entries = load_entries(user_id=user_id)
#     new_entries = [e for e in entries if str(e.get("id", "")).strip() != entry_id]
#     if len(new_entries) == len(entries):
#         return False
#     _user_file(user_id).write_text(
#         json.dumps(new_entries, indent=2, ensure_ascii=False), encoding="utf-8"
#     )
#     return True


# def clear_entries(user_id: str) -> None:
#     _user_file(user_id).write_text("[]", encoding="utf-8")





"""Tiny local file store for journal entries (no cloud; stays on this machine)."""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

_MAX_ENTRIES = 400

_DIR = Path(__file__).resolve().parent / "data"
_FILE = _DIR / "journal_entries.json"


def _ensure_dir() -> None:
    _DIR.mkdir(parents=True, exist_ok=True)


def load_entries() -> list[dict]:
    if not _FILE.is_file():
        return []
    try:
        raw = _FILE.read_text(encoding="utf-8")
        data = json.loads(raw)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def delete_entry(index: int) -> None:
    entries = load_entries()
    if 0 <= index < len(entries):
        entries.pop(index)
        _ensure_dir()
        _FILE.write_text(json.dumps(entries, indent=2, ensure_ascii=False), encoding="utf-8")


def save_entry(text: str) -> None:
    text = (text or "").strip()
    if not text:
        return
    _ensure_dir()
    entries = load_entries()
    entries.insert(
        0,
        {
            "ts": datetime.now().isoformat(timespec="seconds"),
            "text": text,
        },
    )
    entries = entries[:_MAX_ENTRIES]
    _FILE.write_text(json.dumps(entries, indent=2, ensure_ascii=False), encoding="utf-8")
