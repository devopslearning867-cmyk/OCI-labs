from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from services.app_audit_store import get_app_audits
from services.oci_identity_service import OCIIdentityService


class AuditOverviewView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        app_audits = get_app_audits()

        oci_users = []
        try:
            token = OCIIdentityService.get_access_token()
            users = OCIIdentityService.list_users(
                token,
                count=200,
                attributes=[
                    "id",
                    "userName",
                    "displayName",
                    "active",
                    "emails",
                    "groups",
                    "meta",
                    "idcsCreatedBy",
                    "idcsLastModifiedBy",
                ],
            )

            for user in users:
                groups = user.get("groups", []) or []
                emails = user.get("emails", []) or []
                oci_users.append(
                    {
                        "id": user.get("id", "N/A"),
                        "user_created_time": user.get("meta", {}).get("created", "N/A"),
                        "last_modified_time": user.get("meta", {}).get("lastModified", "N/A"),
                        "created_by": user.get("idcsCreatedBy", {}).get("display", "Not documented in Oracle docs."),
                        "last_modified_by": user.get("idcsLastModifiedBy", {}).get("display", "Not documented in Oracle docs."),
                        "created_username": user.get("userName", "N/A"),
                        "display_name": user.get("displayName", "N/A"),
                        "active": user.get("active", "N/A"),
                        "emails": ", ".join([email.get("value", "") for email in emails if email.get("value")]) or "N/A",
                        "user_group": ", ".join(
                            [group.get("display", "") for group in groups if group.get("display")]
                        ) or "N/A",
                        "user_access_level": "Not documented in Oracle docs.",
                        "home_region": "Not documented in Oracle docs.",
                        "sign_on_policy_matched": "Not documented in Oracle docs.",
                        "event_type": "CURRENT_OCI_USER",
                        "application_access_logs": "N/A",
                        "event_name": "CURRENT_USER_STATE",
                        "actions_performed_by_user": "Not documented in Oracle docs.",
                        "details": user,
                    }
                )
        except Exception as exc:
            oci_users = [
                {
                    "id": "N/A",
                    "user_created_time": "N/A",
                    "last_modified_time": "N/A",
                    "created_by": "N/A",
                    "last_modified_by": "N/A",
                    "created_username": "N/A",
                    "display_name": "N/A",
                    "active": "N/A",
                    "emails": "N/A",
                    "user_group": "N/A",
                    "user_access_level": "N/A",
                    "home_region": "Not documented in Oracle docs.",
                    "sign_on_policy_matched": "Not documented in Oracle docs.",
                    "event_type": "OCI_FETCH_ERROR",
                    "application_access_logs": "FAILED",
                    "event_name": "OCI_CURRENT_USERS_FETCH",
                    "actions_performed_by_user": str(exc),
                    "details": {"error": str(exc)},
                }
            ]

        return Response(
            {
                "application_user_audits": app_audits,
                "oci_current_users": oci_users,
                "oci_console_audits_note": (
                    "Live OCI Console audit events are not included here yet. "
                    "Oracle says new audit data should come from OCI Audit ListEvents, not Identity Domains AuditEvents."
                ),
            },
            status=status.HTTP_200_OK,
        )