SCENARIO_003_MANIFEST = {
    "code": "scenario_003_scim_provisioning_failure",
    "title": "SCIM Provisioning Failing: Entra → OCI Identity Domains",
    "category": "IAM Domains",
    "level": "Medium",
    "status": "Ready",
    "points": 10,
    "required_access": {
        "oci": "OCI Identity Domain Administrator",
        "azure": "Microsoft Entra Administrator",
    },
    "systems": [
        "OCI Identity Domains",
        "Microsoft Entra Enterprise Application",
    ],
    "success_target_username": "entra-scim-lab-user",
}