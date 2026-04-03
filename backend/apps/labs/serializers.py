from rest_framework import serializers


class LabSerializer(serializers.Serializer):
    name = serializers.CharField()
    slug = serializers.CharField()
    level = serializers.CharField()
    status = serializers.CharField()
    estimated_minutes = serializers.IntegerField()
    summary = serializers.CharField()
    task_name = serializers.CharField()
    task_target_username = serializers.CharField()


class StartLabResponseSerializer(serializers.Serializer):
    message = serializers.CharField()
    lab_slug = serializers.CharField()
    session_status = serializers.CharField()
    launch_mode = serializers.CharField()
    oci_username = serializers.CharField()
    oci_password = serializers.CharField()
    console_url = serializers.CharField()
    expires_at = serializers.CharField()
    ttl_minutes = serializers.IntegerField()
    task_name = serializers.CharField()
    task_target_username = serializers.CharField()
    note = serializers.CharField()


class SubmitLabResponseSerializer(serializers.Serializer):
    success = serializers.BooleanField()
    message = serializers.CharField()
    task_target_username = serializers.CharField()
    verification_status = serializers.CharField()
    points_awarded = serializers.IntegerField()


class TerminateLabResponseSerializer(serializers.Serializer):
    success = serializers.BooleanField()
    message = serializers.CharField()
    session_status = serializers.CharField()