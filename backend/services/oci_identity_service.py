import base64
import random
import secrets
import string
import threading
from datetime import datetime, timedelta, timezone

import requests

from services.runtime_config_service import get_runtime_value


class OCIIdentityServiceError(Exception):
    pass


class OCIIdentityService:
    @staticmethod
    def _cfg():
        return {
            "domain_url": get_runtime_value("OCI_ID_DOMAIN_URL", "").rstrip("/"),
            "client_id": get_runtime_value("OCI_CLIENT_ID", ""),
            "client_secret": get_runtime_value("OCI_CLIENT_SECRET", ""),
            "group_name": get_runtime_value("OCI_GROUP_NAME", "LabConsoleUsers"),
            "console_url": get_runtime_value("OCI_CONSOLE_URL", "https://cloud.oracle.com/"),
            "lab_email_domain": get_runtime_value("OCI_LAB_EMAIL_DOMAIN", "lab.example.com").replace("@", ""),
            "lab_ttl_minutes": int(get_runtime_value("OCI_LAB_TTL_MINUTES", "30") or "30"),
        }

    @staticmethod
    def _check_config():
        cfg = OCIIdentityService._cfg()
        required = {
            "OCI_ID_DOMAIN_URL": cfg["domain_url"],
            "OCI_CLIENT_ID": cfg["client_id"],
            "OCI_CLIENT_SECRET": cfg["client_secret"],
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
        cfg = OCIIdentityService._cfg()

        auth = base64.b64encode(
            f'{cfg["client_id"]}:{cfg["client_secret"]}'.encode("utf-8")
        ).decode("utf-8")

        headers = {
            "Authorization": f"Basic {auth}",
            "Content-Type": "application/x-www-form-urlencoded",
        }

        data = "grant_type=client_credentials&scope=urn:opc:idm:__myscopes__"

        response = OCIIdentityService._request(
            method="POST",
            url=f'{cfg["domain_url"]}/oauth2/v1/token',
            headers=headers,
            data=data,
        )

        access_token = response.get("access_token")
        if not access_token:
            raise OCIIdentityServiceError("Access token not returned by OCI.")
        return access_token

    @staticmethod
    def _generate_lab_email(app_username, lab_slug):
        cfg = OCIIdentityService._cfg()
        safe_user = "".join(ch.lower() for ch in app_username if ch.isalnum())
        suffix = random.randint(1000, 9999)
        safe_slug = "".join(ch.lower() for ch in lab_slug if ch.isalnum())
        return f'{safe_user}-{safe_slug}-{suffix}@{cfg["lab_email_domain"]}'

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
        cfg = OCIIdentityService._cfg()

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
            url=f'{cfg["domain_url"]}/admin/v1/Users',
            headers=headers,
            json_body=payload,
        )

    @staticmethod
    def set_password(token, user_id, password):
        cfg = OCIIdentityService._cfg()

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
            url=f'{cfg["domain_url"]}/admin/v1/UserPasswordChanger/{user_id}',
            headers=headers,
            json_body=payload,
        )

    @staticmethod
    def get_group(token):
        cfg = OCIIdentityService._cfg()
        headers = {"Authorization": f"Bearer {token}"}
        filter_value = requests.utils.quote(f'displayName eq "{cfg["group_name"]}"')

        response = OCIIdentityService._request(
            method="GET",
            url=f'{cfg["domain_url"]}/admin/v1/Groups?filter={filter_value}',
            headers=headers,
        )

        resources = response.get("Resources", [])
        if not resources:
            raise OCIIdentityServiceError(
                f'OCI group "{cfg["group_name"]}" not found.'
            )

        return resources[0]

    @staticmethod
    def add_user_to_group(token, group_id, user_id):
        cfg = OCIIdentityService._cfg()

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
            url=f'{cfg["domain_url"]}/admin/v1/Groups/{group_id}',
            headers=headers,
            json_body=payload,
        )

    @staticmethod
    def find_user_by_username(token, username):
        cfg = OCIIdentityService._cfg()
        headers = {"Authorization": f"Bearer {token}"}
        filter_value = requests.utils.quote(f'userName eq "{username}"')

        response = OCIIdentityService._request(
            method="GET",
            url=f'{cfg["domain_url"]}/admin/v1/Users?filter={filter_value}&attributeSets=all',
            headers=headers,
        )

        resources = response.get("Resources", [])
        if not resources:
            return None

        return resources[0]

    @staticmethod
    def get_user_by_id(token, user_id):
        cfg = OCIIdentityService._cfg()
        headers = {"Authorization": f"Bearer {token}"}
        return OCIIdentityService._request(
            method="GET",
            url=f'{cfg["domain_url"]}/admin/v1/Users/{user_id}?attributeSets=all',
            headers=headers,
        )

    @staticmethod
    def list_users(token, count=100, attributes=None):
        cfg = OCIIdentityService._cfg()
        headers = {"Authorization": f"Bearer {token}"}

        url = f'{cfg["domain_url"]}/admin/v1/Users?count={count}'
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
        cfg = OCIIdentityService._cfg()
        headers = {"Authorization": f"Bearer {token}"}
        return OCIIdentityService._request(
            method="DELETE",
            url=f'{cfg["domain_url"]}/admin/v1/Users/{user_id}?forceDelete=true',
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
        cfg = OCIIdentityService._cfg()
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

            OCIIdentityService.schedule_delete(user_id, cfg["lab_ttl_minutes"])

            expires_at = (
                datetime.now(timezone.utc) + timedelta(minutes=cfg["lab_ttl_minutes"])
            ).isoformat()

            return {
                "oci_username": user_email,
                "oci_password": password,
                "console_url": cfg["console_url"],
                "user_id": user_id,
                "expires_at": expires_at,
                "ttl_minutes": cfg["lab_ttl_minutes"],
            }
        except Exception:
            if created_user and created_user.get("id"):
                try:
                    OCIIdentityService.delete_user(token, created_user["id"])
                except Exception:
                    pass
            raise

    @staticmethod
    def create_non_service_user_all_capabilities_false():
        cfg = OCIIdentityService._cfg()
        token = OCIIdentityService.get_access_token()

        username = f"cf-rt-sa-lab{random.randint(100000, 999999)}"
        email = f"{username}@anz.com"

        payload = {
            "schemas": [
                "urn:ietf:params:scim:schemas:core:2.0:User",
                "urn:ietf:params:scim:schemas:oracle:idcs:extension:user:User",
                "urn:ietf:params:scim:schemas:oracle:idcs:extension:capabilities:User",
            ],
            "userName": username,
            "name": {
                "givenName": "Cloud",
                "familyName": "RuntimeRestrictedUser",
            },
            "emails": [
                {
                    "primary": True,
                    "value": email,
                    "type": "work",
                    "verified": False,
                }
            ],
            "active": True,
            "urn:ietf:params:scim:schemas:oracle:idcs:extension:user:User": {
                "serviceUser": False,
                "preferredUiLandingPage": "MyApps",
            },
            "urn:ietf:params:scim:schemas:oracle:idcs:extension:capabilities:User": {
                "canUseApiKeys": False,
                "canUseConsolePassword": False,
                "canUseAuthTokens": False,
                "canUseSmtpCredentials": False,
                "canUseOAuth2ClientCredentials": False,
                "canUseCustomerSecretKeys": False,
                "canUseDbCredentials": False,
            },
        }

        created_user = OCIIdentityService._request(
            method="POST",
            url=f'{cfg["domain_url"]}/admin/v1/Users?attributeSets=all',
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/scim+json",
            },
            json_body=payload,
        )

        return created_user