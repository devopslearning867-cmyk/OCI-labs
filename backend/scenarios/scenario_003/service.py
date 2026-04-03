from .manifest import SCENARIO_003_MANIFEST

SCENARIO_003_SESSIONS = {}


class Scenario003Service:
    @staticmethod
    def _session_key(app_user_id):
        return f"scenario003:{app_user_id}"

    @staticmethod
    def launch(app_user_id, app_username):
        session_key = Scenario003Service._session_key(app_user_id)

        result = {
            "scenario": SCENARIO_003_MANIFEST,
            "status": "STARTED",
            "message": "Scenario 003 launched successfully.",
            "hint": {
                "problem_statement": "SCIM provisioning from Entra to OCI is failing.",
                "what_to_check": [
                    "Provisioning Mode must be Automatic",
                    "Tenant URL must end with /admin/v1",
                    "Secret token must be valid",
                    "Users or groups must be assigned",
                    "Provisioning must be started",
                ],
                "expected_fix": "Fix the broken provisioning setup in Entra so the target user gets provisioned into OCI.",
            },
            "systems": {
                "azure_portal": "https://portal.azure.com",
                "oci_console": "https://cloud.oracle.com/",
            },
            "expected_username": SCENARIO_003_MANIFEST["success_target_username"],
            "launched_by": app_username,
        }

        SCENARIO_003_SESSIONS[session_key] = result
        return result

    @staticmethod
    def status(app_user_id):
        session_key = Scenario003Service._session_key(app_user_id)
        return SCENARIO_003_SESSIONS.get(
            session_key,
            {
                "scenario": SCENARIO_003_MANIFEST,
                "status": "NOT_STARTED",
                "message": "Scenario 003 not started yet.",
            },
        )

    @staticmethod
    def validate(app_user_id):
        session_key = Scenario003Service._session_key(app_user_id)
        session = SCENARIO_003_SESSIONS.get(session_key)

        if not session:
            return {
                "success": False,
                "verification_status": "NOT_STARTED",
                "message": "Scenario 003 is not started.",
                "points_awarded": 0,
            }

        return {
            "success": False,
            "verification_status": "PENDING",
            "message": (
                'Validation stub is working. Next step is OCI-side real validation '
                'for user "entra-scim-lab-user".'
            ),
            "points_awarded": 0,
        }

    @staticmethod
    def terminate(app_user_id):
        session_key = Scenario003Service._session_key(app_user_id)
        SCENARIO_003_SESSIONS.pop(session_key, None)

        return {
            "success": True,
            "session_status": "TERMINATED",
            "message": "Scenario 003 terminated successfully.",
        }