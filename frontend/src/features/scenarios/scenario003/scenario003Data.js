export const scenario003Info = {
  title: "SCIM Provisioning Failing: Entra → OCI Identity Domains",
  summary:
    "Fix a pre-broken Entra provisioning configuration so the target user provisions into OCI Identity Domains.",
  targetUsername: "entra-scim-lab-user",
  checks: [
    "Provisioning Mode must be Automatic",
    "Tenant URL must end with /admin/v1",
    "Secret token must be valid",
    "Users or groups must be assigned",
    "Provisioning must be started",
  ],
};