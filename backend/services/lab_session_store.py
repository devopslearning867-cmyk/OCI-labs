import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

LAB_SESSIONS_FILE = DATA_DIR / "lab_sessions.json"


def _read():
    if not LAB_SESSIONS_FILE.exists():
        return {}

    try:
        with open(LAB_SESSIONS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except Exception:
        return {}


def _write(data):
    with open(LAB_SESSIONS_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def get_session(session_key):
    return _read().get(session_key)


def upsert_session(session_key, session_data):
    data = _read()
    data[session_key] = session_data
    _write(data)


def delete_session(session_key):
    data = _read()
    data.pop(session_key, None)
    _write(data)


def list_sessions():
    return _read()