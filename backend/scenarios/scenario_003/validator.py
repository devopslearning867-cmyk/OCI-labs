from services.oci_identity_service import OCIIdentityService


class Scenario003Validator:
    @staticmethod
    def validate_user_exists(expected_username):
        token = OCIIdentityService.get_access_token()
        user = OCIIdentityService.find_user_by_username(token, expected_username)

        return {
            "success": bool(user),
            "expected_username": expected_username,
            "oci_user": user,
        }