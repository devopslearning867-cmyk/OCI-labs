import os
from pathlib import Path
from dotenv import dotenv_values

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"

FIELD_DEFINITIONS = [
    {
        "section": "Admin Access",
        "key": "APP_ADMIN_USERNAME",
        "label": "Admin Username",
        "type": "text",
        "description": "Admin UI username",
        "restart_required": False,
        "default": "venu",
    },
    {
        "section": "Admin Access",
        "key": "APP_ADMIN_PASSWORD",
        "label": "Admin Password",
        "type": "password",
        "description": "Admin UI password",
        "restart_required": False,
        "default": "venu@2026",
    },
    {
        "section": "Application",
        "key": "SECRET_KEY",
        "label": "Secret Key",
        "type": "password",
        "description": "Django secret key",
        "restart_required": True,
        "default": "",
    },
    {
        "section": "Application",
        "key": "DEBUG",
        "label": "Debug",
        "type": "boolean",
        "description": "Django debug mode",
        "restart_required": True,
        "default": "True",
    },
    {
        "section": "Application",
        "key": "ALLOWED_HOSTS",
        "label": "Allowed Hosts",
        "type": "text",
        "description": "Comma-separated hosts",
        "restart_required": True,
        "default": "127.0.0.1,localhost",
    },
    {
        "section": "Application",
        "key": "GOOGLE_CLIENT_ID",
        "label": "Google Client ID",
        "type": "text",
        "description": "Optional Google login client ID",
        "restart_required": False,
        "default": "",
    },
    {
        "section": "OCI Identity",
        "key": "OCI_ID_DOMAIN_URL",
        "label": "OCI Identity Domain URL",
        "type": "text",
        "description": "Example: https://idcs-xxxx.identity.oraclecloud.com",
        "restart_required": False,
        "default": "",
    },
    {
        "section": "OCI Identity",
        "key": "OCI_CLIENT_ID",
        "label": "OCI Client ID",
        "type": "text",
        "description": "OCI confidential application client ID",
        "restart_required": False,
        "default": "",
    },
    {
        "section": "OCI Identity",
        "key": "OCI_CLIENT_SECRET",
        "label": "OCI Client Secret",
        "type": "password",
        "description": "OCI confidential application client secret",
        "restart_required": False,
        "default": "",
    },
    {
        "section": "OCI Identity",
        "key": "OCI_GROUP_NAME",
        "label": "OCI Group Name",
        "type": "text",
        "description": "Lab group for temp lab users",
        "restart_required": False,
        "default": "LabConsoleUsers",
    },
    {
        "section": "OCI Identity",
        "key": "OCI_CONSOLE_URL",
        "label": "OCI Console URL",
        "type": "text",
        "description": "Example: https://cloud.oracle.com/",
        "restart_required": False,
        "default": "https://cloud.oracle.com/",
    },
    {
        "section": "OCI Identity",
        "key": "OCI_LAB_EMAIL_DOMAIN",
        "label": "OCI Lab Email Domain",
        "type": "text",
        "description": "Example: lab.example.com",
        "restart_required": False,
        "default": "lab.example.com",
    },
    {
        "section": "OCI Identity",
        "key": "OCI_LAB_TTL_MINUTES",
        "label": "OCI Lab TTL Minutes",
        "type": "number",
        "description": "Lab expiry in minutes",
        "restart_required": False,
        "default": "30",
    },
    {
        "section": "OCI Identity",
        "key": "OCI_LAB_TASK_USERNAME",
        "label": "OCI Lab Task Username",
        "type": "text",
        "description": "Default validation username for user-creation lab",
        "restart_required": False,
        "default": "reallabtestuser",
    },
    {
        "section": "OCI OCI CLI Details",
        "key": "OCI_TENANCY_OCID",
        "label": "OCI Tenancy OCID",
        "type": "text",
        "description": "Optional OCI tenancy OCID",
        "restart_required": False,
        "default": "",
    },
    {
        "section": "OCI OCI CLI Details",
        "key": "OCI_USER_OCID",
        "label": "OCI User OCID",
        "type": "text",
        "description": "Optional OCI user OCID",
        "restart_required": False,
        "default": "",
    },
    {
        "section": "OCI OCI CLI Details",
        "key": "OCI_COMPARTMENT_OCID",
        "label": "OCI Compartment OCID",
        "type": "text",
        "description": "Optional OCI compartment OCID",
        "restart_required": False,
        "default": "",
    },
    {
        "section": "OCI OCI CLI Details",
        "key": "OCI_FINGERPRINT",
        "label": "OCI Fingerprint",
        "type": "text",
        "description": "Optional OCI API key fingerprint",
        "restart_required": False,
        "default": "",
    },
    {
        "section": "OCI OCI CLI Details",
        "key": "OCI_REGION",
        "label": "OCI Region",
        "type": "text",
        "description": "Optional OCI region",
        "restart_required": False,
        "default": "",
    },
    {
        "section": "OCI OCI CLI Details",
        "key": "OCI_PRIVATE_KEY_PATH",
        "label": "OCI Private Key Path",
        "type": "text",
        "description": "Optional path to OCI API private key",
        "restart_required": False,
        "default": "",
    },
]

FIELD_MAP = {field["key"]: field for field in FIELD_DEFINITIONS}


def _read_env_map():
    if not ENV_FILE.exists():
        return {}

    values = dotenv_values(ENV_FILE)
    return {key: "" if value is None else str(value) for key, value in values.items()}


def get_runtime_value(key, default=""):
    env_map = _read_env_map()
    if key in env_map:
        return env_map[key]
    field = FIELD_MAP.get(key)
    if field:
        return field.get("default", default)
    return os.getenv(key, default)


def get_runtime_config_dict():
    result = {}
    for field in FIELD_DEFINITIONS:
        result[field["key"]] = get_runtime_value(
            field["key"],
            field.get("default", ""),
        )
    return result


def _normalize_value(field_type, value):
    if field_type == "boolean":
        return "True" if str(value).lower() in ("true", "1", "yes", "on") else "False"
    if field_type == "number":
        return str(value).strip() or "0"
    return str(value)


def get_settings_payload():
    current = _read_env_map()
    grouped = {}

    for field in FIELD_DEFINITIONS:
        section = field["section"]
        grouped.setdefault(section, [])
        grouped[section].append(
            {
                "key": field["key"],
                "label": field["label"],
                "type": field["type"],
                "description": field["description"],
                "restart_required": field["restart_required"],
                "value": current.get(field["key"], field.get("default", "")),
            }
        )

    return {
        "sections": [
            {
                "name": section_name,
                "fields": fields,
            }
            for section_name, fields in grouped.items()
        ],
        "note": "OCI-related fields apply immediately. Django core settings like SECRET_KEY, DEBUG, and ALLOWED_HOSTS require backend restart.",
    }


def save_settings(updates):
    normalized_updates = {}

    for key, value in updates.items():
        if key not in FIELD_MAP:
            continue
        field_type = FIELD_MAP[key]["type"]
        normalized_updates[key] = _normalize_value(field_type, value)

    existing_lines = []
    if ENV_FILE.exists():
        existing_lines = ENV_FILE.read_text(encoding="utf-8").splitlines()

    output_lines = []
    seen_keys = set()

    for line in existing_lines:
        stripped = line.strip()

        if not stripped or stripped.startswith("#") or "=" not in line:
            output_lines.append(line)
            continue

        key, _, current_value = line.partition("=")
        key_name = key.strip()

        if key_name in normalized_updates:
            output_lines.append(f"{key_name}={normalized_updates[key_name]}")
            seen_keys.add(key_name)
        else:
            output_lines.append(line)

    for key, value in normalized_updates.items():
        if key not in seen_keys:
            output_lines.append(f"{key}={value}")

    ENV_FILE.write_text("\n".join(output_lines) + "\n", encoding="utf-8")

    for key, value in normalized_updates.items():
        os.environ[key] = value

    return get_settings_payload()