import random
from services.oci_identity_service import OCIIdentityService
from .manifest import SCENARIO_004_MANIFEST


class Scenario004Service:

    @staticmethod
    def _generate_username():
        return f"lab-svc-{random.randint(1000,9999)}"

    @staticmethod
    def create_service_user():
        token = OCIIdentityService.get_access_token()

        username = Scenario004Service._generate_username()
        email = f"{username}@example.com"

        payload = {
            "schemas": [
                "urn:ietf:params:scim:schemas:core:2.0:User",
                "urn:ietf:params:scim:schemas:oracle:idcs:extension:user:User",
                "urn:ietf:params:scim:schemas:oracle:idcs:extension:capabilities:User"
            ],
            "userName": username,
            "name": {
                "givenName": "Lab",
                "familyName": "ServiceUser"
            },
            "emails": [
                {
                    "value": email,
                    "type": "work",
                    "primary": True
                }
            ],
            "active": True,

            # 🔥 IMPORTANT
            "urn:ietf:params:scim:schemas:oracle:idcs:extension:user:User": {
                "serviceUser": True
            },

            # 🔥 ALL CAPABILITIES FALSE
            "urn:ietf:params:scim:schemas:oracle:idcs:extension:capabilities:User": {
                "canUseApiKeys": False,
                "canUseConsolePassword": False,
                "canUseAuthTokens": False,
                "canUseSmtpCredentials": False,
                "canUseOAuth2ClientCredentials": False,
                "canUseCustomerSecretKeys": False,
                "canUseDbCredentials": False
            }
        }

        user = OCIIdentityService._request(
            method="POST",
            url=f"{OCIIdentityService.DOMAIN_URL}/admin/v1/Users",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/scim+json"
            },
            json_body=payload
        )

        return {
            "success": True,
            "username": username,
            "user_id": user.get("id")
        }