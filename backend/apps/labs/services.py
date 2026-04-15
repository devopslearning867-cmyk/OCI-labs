import os
from datetime import datetime, timezone, timedelta
from pathlib import Path

from dotenv import load_dotenv
from rest_framework.exceptions import NotFound, ValidationError

from services.app_audit_store import append_app_audit
from services.lab_session_store import delete_session, get_session, upsert_session
from services.oci_identity_service import OCIIdentityService

BASE_DIR = Path(__file__).resolve().parent.parent.parent
load_dotenv(BASE_DIR / ".env", override=True)

OCI_LAB_TASK_USERNAME = os.getenv("OCI_LAB_TASK_USERNAME", "reallabtestuser")


class LabService:
    LABS = [
        {
            "name": "Linux Basics Lab",
            "slug": "linux-basics-lab",
            "level": "Easy",
            "status": "Ready",
            "estimated_minutes": 30,
            "summary": "Launch a temporary OCI Console user for lab access.",
            "task_name": "Create user in OCI Identity Domain",
            "task_target_username": OCI_LAB_TASK_USERNAME,
        },
        {
            "name": "Create OCI User (serviceUser false, all capabilities false)",
            "slug": "service-user-lab",
            "level": "Medium",
            "status": "Ready",
            "estimated_minutes": 30,
            "summary": "Create a real OCI user with serviceUser=false and all capabilities disabled.",
            "task_name": "Validate OCI user fields",
            "task_target_username": "",
        },
    ]

    @staticmethod
    def list_labs():
        return LabService.LABS

    @staticmethod
    def get_lab_by_slug(slug):
        for lab in LabService.LABS:
            if lab["slug"] == slug:
                return lab
        raise NotFound("Lab not found.")

    @staticmethod
    def _get_session_key(app_user_id, slug):
        return f"{app_user_id}:{slug}"

    @staticmethod
    def _is_expired(session):
        expires_at = session.get("expires_at")
        if not expires_at:
            return False
        return datetime.now(timezone.utc) >= datetime.fromisoformat(expires_at)

    @staticmethod
    def _cleanup_session_resources(session):
        if not session:
            return

        created_user_id = session.get("created_user_id")
        if created_user_id:
            try:
                OCIIdentityService.delete_user_immediately(created_user_id)
            except Exception:
                pass

        oci_temp_user_id = session.get("oci_temp_user_id")
        if oci_temp_user_id:
            try:
                OCIIdentityService.delete_user_immediately(oci_temp_user_id)
            except Exception:
                pass

    @staticmethod
    def _expire_if_needed(session_key, session):
        if not session:
            return None

        if not LabService._is_expired(session):
            return session

        LabService._cleanup_session_resources(session)

        append_app_audit(
            event_name="LAB_EXPIRED_AUTO_CLEANUP",
            actor_username="SYSTEM",
            created_username=session.get("created_username", session.get("oci_username", "N/A")),
            lab_name=session.get("lab_name", "N/A"),
            actions_performed_by_user="Expired lab session cleanup executed",
            application_access_logs="SUCCESS",
            lab_end_time=datetime.now(timezone.utc).isoformat(),
            details=session,
        )

        delete_session(session_key)
        return None

    @staticmethod
    def _build_launch_response(lab, session):
        return {
            "message": session.get("message", f"{lab['name']} is active."),
            "lab_slug": lab["slug"],
            "session_status": session["status"],
            "launch_mode": session.get("launch_mode", "OCI_IDENTITY_DOMAIN_USER"),
            "oci_username": session.get("oci_username", session.get("created_username", "")),
            "oci_password": session.get("oci_password", "Not applicable for this lab"),
            "console_url": session.get("console_url", ""),
            "expires_at": session["expires_at"],
            "ttl_minutes": session["ttl_minutes"],
            "task_name": lab["task_name"],
            "task_target_username": session.get("task_target_username", lab.get("task_target_username", "")),
            "note": session.get("note", ""),
            "started_at": session["started_at"],
            "validated": session["validated"],
            "points_awarded": session["points_awarded"],
            "resource_preview": session.get("resource_preview", {}),
            "oci_user_id": session.get("created_user_id", ""),
        }

    @staticmethod
    def _get_active_session(app_user_id, slug):
        session_key = LabService._get_session_key(app_user_id, slug)
        session = get_session(session_key)
        session = LabService._expire_if_needed(session_key, session)

        if not session or session.get("status") != "STARTED":
            raise ValidationError("No active lab session found for this user.")

        return session_key, session

    @staticmethod
    def get_lab_status(slug, app_user_id):
        lab = LabService.get_lab_by_slug(slug)
        session_key = LabService._get_session_key(app_user_id, slug)
        session = get_session(session_key)
        session = LabService._expire_if_needed(session_key, session)

        if not session:
            return {
                "lab_slug": slug,
                "session_status": "NOT_STARTED",
            }

        return LabService._build_launch_response(lab, session)

    @staticmethod
    def start_lab(slug, app_username, app_user_id):
        lab = LabService.get_lab_by_slug(slug)

        if lab["status"] != "Ready":
            raise ValidationError("This lab is not launchable yet.")

        session_key = LabService._get_session_key(app_user_id, slug)
        existing = get_session(session_key)
        existing = LabService._expire_if_needed(session_key, existing)

        if existing and existing.get("status") == "STARTED":
            return LabService._build_launch_response(lab, existing)

        if slug == "linux-basics-lab":
            credentials = OCIIdentityService.provision_temporary_console_user(
                app_username=app_username,
                lab_slug=slug,
            )

            session = {
                "status": "STARTED",
                "lab_slug": slug,
                "lab_name": lab["name"],
                "launch_mode": "OCI_IDENTITY_DOMAIN_USER",
                "oci_temp_user_id": credentials["user_id"],
                "oci_username": credentials["oci_username"],
                "oci_password": credentials["oci_password"],
                "console_url": credentials["console_url"],
                "expires_at": credentials["expires_at"],
                "ttl_minutes": credentials["ttl_minutes"],
                "points_awarded": 0,
                "validated": False,
                "started_at": datetime.now(timezone.utc).isoformat(),
                "task_target_username": OCI_LAB_TASK_USERNAME,
                "note": "Create the requested user in OCI and return to the app to validate.",
                "message": f"{lab['name']} started successfully.",
            }

            upsert_session(session_key, session)

            append_app_audit(
                event_name="LAB_STARTED",
                actor_username=app_username,
                created_username=credentials["oci_username"],
                lab_name=lab["name"],
                actions_performed_by_user=f"Started lab {lab['name']}",
                application_access_logs="SUCCESS",
                details=session,
            )

            return LabService._build_launch_response(lab, session)

        if slug == "service-user-lab":
            created_user = OCIIdentityService.create_non_service_user_all_capabilities_false()
            created_username = created_user.get("userName", "")
            created_user_id = created_user.get("id", "")
            expires_at = (datetime.now(timezone.utc) + timedelta(minutes=30)).isoformat()

            session = {
                "status": "STARTED",
                "lab_slug": slug,
                "lab_name": lab["name"],
                "launch_mode": "OCI_RESTRICTED_USER_CREATE",
                "created_user_id": created_user_id,
                "created_username": created_username,
                "oci_username": created_username,
                "oci_password": "Not applicable for this lab",
                "console_url": "https://cloud.oracle.com/",
                "expires_at": expires_at,
                "ttl_minutes": 30,
                "points_awarded": 0,
                "validated": False,
                "started_at": datetime.now(timezone.utc).isoformat(),
                "task_target_username": created_username,
                "note": "The app already created the OCI user. Click Submit to validate serviceUser=false and all capability flags=false, or Terminate to delete it.",
                "message": "OCI user created successfully with serviceUser=false.",
                "resource_preview": created_user,
            }

            upsert_session(session_key, session)

            append_app_audit(
                event_name="RESTRICTED_USER_LAB_STARTED",
                actor_username=app_username,
                created_username=created_username,
                lab_name=lab["name"],
                actions_performed_by_user="Created OCI user with serviceUser=false and capability flags false",
                application_access_logs="SUCCESS",
                details=created_user,
            )

            return LabService._build_launch_response(lab, session)

        raise ValidationError("Unsupported lab slug.")

    @staticmethod
    def submit_lab(slug, app_user_id, app_username):
        lab = LabService.get_lab_by_slug(slug)
        session_key, session = LabService._get_active_session(app_user_id, slug)

        if slug == "linux-basics-lab":
            token = OCIIdentityService.get_access_token()
            verified_user = OCIIdentityService.find_user_by_username(
                token,
                OCI_LAB_TASK_USERNAME,
            )

            if not verified_user:
                append_app_audit(
                    event_name="LAB_SUBMIT_FAILED",
                    actor_username=app_username,
                    created_username=OCI_LAB_TASK_USERNAME,
                    lab_name=lab["name"],
                    actions_performed_by_user=f"Submitted lab {lab['name']} but target user not found",
                    application_access_logs="FAILED",
                    details=session,
                )
                return {
                    "success": False,
                    "message": f'Task not complete yet. User "{OCI_LAB_TASK_USERNAME}" was not found in OCI.',
                    "task_target_username": OCI_LAB_TASK_USERNAME,
                    "verification_status": "PENDING",
                    "points_awarded": 0,
                }

            if not session["validated"]:
                session["validated"] = True
                session["points_awarded"] = 10
                upsert_session(session_key, session)

            append_app_audit(
                event_name="LAB_SUBMIT_SUCCESS",
                actor_username=app_username,
                created_username=OCI_LAB_TASK_USERNAME,
                lab_name=lab["name"],
                actions_performed_by_user=f"Validated task in {lab['name']}",
                application_access_logs="SUCCESS",
                details={"session": session, "verified_user": verified_user},
            )

            return {
                "success": True,
                "message": f'Task verified successfully. User "{OCI_LAB_TASK_USERNAME}" exists in OCI.',
                "task_target_username": OCI_LAB_TASK_USERNAME,
                "verification_status": "COMPLETED",
                "points_awarded": session["points_awarded"],
            }

        if slug == "service-user-lab":
            token = OCIIdentityService.get_access_token()
            created_user = OCIIdentityService.get_user_by_id(
                token,
                session["created_user_id"],
            )

            capabilities = created_user.get(
                "urn:ietf:params:scim:schemas:oracle:idcs:extension:capabilities:User",
                {},
            )
            user_ext = created_user.get(
                "urn:ietf:params:scim:schemas:oracle:idcs:extension:user:User",
                {},
            )

            capability_checks = [
                capabilities.get("canUseApiKeys") is False,
                capabilities.get("canUseConsolePassword") is False,
                capabilities.get("canUseAuthTokens") is False,
                capabilities.get("canUseSmtpCredentials") is False,
                capabilities.get("canUseOAuth2ClientCredentials") is False,
                capabilities.get("canUseCustomerSecretKeys") is False,
                capabilities.get("canUseDbCredentials") is False,
            ]
            service_user_ok = user_ext.get("serviceUser") is False

            if service_user_ok and all(capability_checks):
                if not session["validated"]:
                    session["validated"] = True
                    session["points_awarded"] = 10
                    session["resource_preview"] = created_user
                    upsert_session(session_key, session)

                append_app_audit(
                    event_name="RESTRICTED_USER_LAB_SUBMIT_SUCCESS",
                    actor_username=app_username,
                    created_username=session["created_username"],
                    lab_name=lab["name"],
                    actions_performed_by_user="Validated OCI user fields with serviceUser=false and capabilities false",
                    application_access_logs="SUCCESS",
                    details=created_user,
                )

                return {
                    "success": True,
                    "message": f'OCI user "{session["created_username"]}" was validated successfully with serviceUser=false.',
                    "task_target_username": session["created_username"],
                    "verification_status": "COMPLETED",
                    "points_awarded": session["points_awarded"],
                }

            append_app_audit(
                event_name="RESTRICTED_USER_LAB_SUBMIT_FAILED",
                actor_username=app_username,
                created_username=session["created_username"],
                lab_name=lab["name"],
                actions_performed_by_user="OCI user fields did not match expected serviceUser=false/capability values",
                application_access_logs="FAILED",
                details=created_user,
            )

            return {
                "success": False,
                "message": "Validation failed. OCI user does not have serviceUser=false with all capability flags=false.",
                "task_target_username": session["created_username"],
                "verification_status": "PENDING",
                "points_awarded": 0,
            }

        raise ValidationError("Unsupported lab slug.")

    @staticmethod
    def terminate_lab(slug, app_user_id, app_username):
        lab = LabService.get_lab_by_slug(slug)
        session_key, session = LabService._get_active_session(app_user_id, slug)

        LabService._cleanup_session_resources(session)

        append_app_audit(
            event_name="LAB_TERMINATED",
            actor_username=app_username,
            created_username=session.get("created_username", session.get("oci_username", "N/A")),
            lab_name=lab["name"],
            actions_performed_by_user=f"Terminated lab {lab['name']}",
            application_access_logs="SUCCESS",
            lab_end_time=datetime.now(timezone.utc).isoformat(),
            details=session,
        )

        delete_session(session_key)

        return {
            "success": True,
            "message": "Lab terminated and OCI-created user resources deleted successfully.",
            "session_status": "TERMINATED",
        }