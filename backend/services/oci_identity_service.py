import base64
import os
import random
import secrets
import string
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env", override=True)

OCI_ID_DOMAIN_URL = os.getenv("OCI_ID_DOMAIN_URL", "").rstrip("/")
OCI_CLIENT_ID = os.getenv("OCI_CLIENT_ID", "")
OCI_CLIENT_SECRET = os.getenv("OCI_CLIENT_SECRET", "")
OCI_GROUP_NAME = os.getenv("OCI_GROUP_NAME", "LabConsoleUsers")
OCI_CONSOLE_URL = os.getenv("OCI_CONSOLE_URL", "https://cloud.oracle.com/")
OCI_LAB_EMAIL_DOMAIN = os.getenv("OCI_LAB_EMAIL_DOMAIN", "lab.example.com")
OCI_LAB_TTL_MINUTES = int(os.getenv("OCI_LAB_TTL_MINUTES", "30"))


class OCIIdentityServiceError(Exception):
    pass


class OCIIdentityService:
    @staticmethod
    def _check_config():
        required = {
            "OCI_ID_DOMAIN_URL": OCI_ID_DOMAIN_URL,
            "OCI_CLIENT_ID": OCI_CLIENT_ID,
            "OCI_CLIENT_SECRET": OCI_CLIENT_SECRET,
            "OCI_GROUP_NAME": OCI_GROUP_NAME,
        }
        missing = [key for key, value in required.items() if not value]
        if missing:
            raise OCIIdentityServiceError(
                f"Missing OCI configuration: {', '.join(missing)}"
            )

    @staticmethod
    def _request(method, url, headers=None, data=None, json_body=None):
        try:
            response = requests.request(
                method=method,
                url=url,
                headers=headers or {},
                data=data,
                json=json_body,
                timeout=30,
            )
        except requests.RequestException as exc:
            raise OCIIdentityServiceError(f"OCI request failed: {exc}") from exc

        if not response.ok:
            try:
                error_body = response.json()
            except Exception:
                error_body = response.text
            raise OCIIdentityServiceError(
                f"OCI request failed ({response.status_code}): {error_body}"
            )

        if response.status_code == 204 or not response.text.strip():
            return {}

        try:
            return response.json()
        except Exception:
            return {"raw": response.text}

    @staticmethod
    def get_access_token():
        OCIIdentityService._check_config()

        auth = base64.b64encode(
            f"{OCI_CLIENT_ID}:{OCI_CLIENT_SECRET}".encode("utf-8")
        ).decode("utf-8")

        headers = {
            "Authorization": f"Basic {auth}",
            "Content-Type": "application/x-www-form-urlencoded",
        }

        data = "grant_type=client_credentials&scope=urn:opc:idm:__myscopes__"

        response = OCIIdentityService._request(
            method="POST",
            url=f"{OCI_ID_DOMAIN_URL}/oauth2/v1/token",
            headers=headers,
            data=data,
        )

        access_token = response.get("access_token")
        if not access_token:
            raise OCIIdentityServiceError("Access token not returned by OCI.")
        return access_token

    @staticmethod
    def _generate_lab_email(app_username, lab_slug):
        safe_user = "".join(ch.lower() for ch in app_username if ch.isalnum())
        suffix = random.randint(1000, 9999)
        safe_slug = "".join(ch.lower() for ch in lab_slug if ch.isalnum())
        return f"{safe_user}-{safe_slug}-{suffix}@{OCI_LAB_EMAIL_DOMAIN}"

    @staticmethod
    def _generate_password(length=16):
        alphabet = string.ascii_letters + string.digits + "@#_!$"
        password = "".join(secrets.choice(alphabet) for _ in range(length))

        if not any(ch.islower() for ch in password):
            password += "a"
        if not any(ch.isupper() for ch in password):
            password += "A"
        if not any(ch.isdigit() for ch in password):
            password += "1"
        if not any(ch in "@#_!$" for ch in password):
            password += "@"

        return password

    @staticmethod
    def create_user(token, user_email):
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/scim+json",
        }

        payload = {
            "schemas": ["urn:ietf:params:scim:schemas:core:2.0:User"],
            "userName": user_email,
            "name": {
                "givenName": "Lab",
                "familyName": "User",
            },
            "emails": [
                {
                    "value": user_email,
                    "type": "work",
                    "primary": True,
                }
            ],
            "active": True,
        }

        return OCIIdentityService._request(
            method="POST",
            url=f"{OCI_ID_DOMAIN_URL}/admin/v1/Users",
            headers=headers,
            json_body=payload,
        )

    @staticmethod
    def set_password(token, user_id, password):
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        }

        payload = {
            "schemas": [
                "urn:ietf:params:scim:schemas:oracle:idcs:UserPasswordChanger"
            ],
            "password": password,
        }

        return OCIIdentityService._request(
            method="PUT",
            url=f"{OCI_ID_DOMAIN_URL}/admin/v1/UserPasswordChanger/{user_id}",
            headers=headers,
            json_body=payload,
        )

    @staticmethod
    def get_group(token):
        headers = {"Authorization": f"Bearer {token}"}
        filter_value = requests.utils.quote(f'displayName eq "{OCI_GROUP_NAME}"')

        response = OCIIdentityService._request(
            method="GET",
            url=f"{OCI_ID_DOMAIN_URL}/admin/v1/Groups?filter={filter_value}",
            headers=headers,
        )

        resources = response.get("Resources", [])
        if not resources:
            raise OCIIdentityServiceError(
                f'OCI group "{OCI_GROUP_NAME}" not found.'
            )

        return resources[0]

    @staticmethod
    def add_user_to_group(token, group_id, user_id):
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/scim+json",
        }

        payload = {
            "schemas": ["urn:ietf:params:scim:api:messages:2.0:PatchOp"],
            "Operations": [
                {
                    "op": "add",
                    "path": "members",
                    "value": [{"value": user_id}],
                }
            ],
        }

        return OCIIdentityService._request(
            method="PATCH",
            url=f"{OCI_ID_DOMAIN_URL}/admin/v1/Groups/{group_id}",
            headers=headers,
            json_body=payload,
        )

    @staticmethod
    def find_user_by_username(token, username):
        headers = {"Authorization": f"Bearer {token}"}
        filter_value = requests.utils.quote(f'userName eq "{username}"')

        response = OCIIdentityService._request(
            method="GET",
            url=f"{OCI_ID_DOMAIN_URL}/admin/v1/Users?filter={filter_value}",
            headers=headers,
        )

        resources = response.get("Resources", [])
        if not resources:
            return None

        return resources[0]

    @staticmethod
    def list_users(token, count=100, attributes=None):
        headers = {"Authorization": f"Bearer {token}"}

        url = f"{OCI_ID_DOMAIN_URL}/admin/v1/Users?count={count}"
        if attributes:
            attr_string = ",".join(attributes)
            url += f"&attributes={requests.utils.quote(attr_string)}"

        response = OCIIdentityService._request(
            method="GET",
            url=url,
            headers=headers,
        )

        return response.get("Resources", [])

    @staticmethod
    def delete_user(token, user_id):
        headers = {"Authorization": f"Bearer {token}"}

        return OCIIdentityService._request(
            method="DELETE",
            url=f"{OCI_ID_DOMAIN_URL}/admin/v1/Users/{user_id}?forceDelete=true",
            headers=headers,
        )

    @staticmethod
    def delete_user_immediately(user_id):
        token = OCIIdentityService.get_access_token()
        return OCIIdentityService.delete_user(token, user_id)

    @staticmethod
    def schedule_delete(user_id, delay_minutes):
        def _delete():
            try:
                OCIIdentityService.delete_user_immediately(user_id)
            except Exception as exc:
                print(f"[OCI cleanup] Failed to delete user {user_id}: {exc}")

        timer = threading.Timer(delay_minutes * 60, _delete)
        timer.daemon = True
        timer.start()

    @staticmethod
    def provision_temporary_console_user(app_username, lab_slug):
        token = OCIIdentityService.get_access_token()

        user_email = OCIIdentityService._generate_lab_email(app_username, lab_slug)
        password = OCIIdentityService._generate_password()

        created_user = None
        try:
            created_user = OCIIdentityService.create_user(token, user_email)
            user_id = created_user["id"]

            OCIIdentityService.set_password(token, user_id, password)

            group = OCIIdentityService.get_group(token)
            OCIIdentityService.add_user_to_group(token, group["id"], user_id)

            OCIIdentityService.schedule_delete(user_id, OCI_LAB_TTL_MINUTES)

            expires_at = (
                datetime.now(timezone.utc) + timedelta(minutes=OCI_LAB_TTL_MINUTES)
            ).isoformat()

            return {
                "oci_username": user_email,
                "oci_password": password,
                "console_url": OCI_CONSOLE_URL,
                "user_id": user_id,
                "expires_at": expires_at,
                "ttl_minutes": OCI_LAB_TTL_MINUTES,
            }
        except Exception:
            if created_user and created_user.get("id"):
                try:
                    OCIIdentityService.delete_user(token, created_user["id"])
                except Exception:
                    pass
            raise