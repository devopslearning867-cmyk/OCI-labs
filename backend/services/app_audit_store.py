import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4
from zoneinfo import ZoneInfo

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

AUDIT_FILE = DATA_DIR / "app_audits.json"


def _read_json_file(path, default_value):
    if not path.exists():
        return default_value

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except Exception:
        return default_value


def _write_json_file(path, data):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def _now_utc():
    return datetime.now(timezone.utc)


def append_app_audit(
    event_name,
    actor_username,
    action_status="SUCCESS",
    created_username="",
    lab_name="",
    event_type="APPLICATION",
    actions_performed_by_user="",
    sign_on_policy_matched="Not documented in Oracle docs.",
    user_group="Not documented in Oracle docs.",
    user_access_level="Not documented in Oracle docs.",
    home_region="Not documented in Oracle docs.",
    application_access_logs="",
    lab_end_time="",
    details=None,
):
    now_utc = _now_utc()
    now_ist = now_utc.astimezone(ZoneInfo("Asia/Kolkata"))
    logs = _read_json_file(AUDIT_FILE, [])

    logs.insert(
        0,
        {
            "id": str(uuid4()),
            "user_created_time_utc": now_utc.isoformat(),
            "user_created_time_ist": now_ist.isoformat(),
            "created_by": actor_username or "Unknown",
            "created_username": created_username or "N/A",
            "lab_name": lab_name or "N/A",
            "lab_end_time": lab_end_time or "N/A",
            "sign_on_policy_matched": sign_on_policy_matched,
            "user_group": user_group,
            "user_access_level": user_access_level,
            "home_region": home_region,
            "event_type": event_type,
            "application_access_logs": application_access_logs or action_status,
            "event_name": event_name,
            "actions_performed_by_user": actions_performed_by_user or event_name,
            "details": details or {},
        },
    )

    if len(logs) > 500:
        logs = logs[:500]

    _write_json_file(AUDIT_FILE, logs)


def get_app_audits():
    return _read_json_file(AUDIT_FILE, [])