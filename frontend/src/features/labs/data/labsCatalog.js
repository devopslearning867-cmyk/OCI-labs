export const LAB_CATEGORIES = [
  "All",
  "IAM Domains",
  "Linux",
  "DevOps",
  "Kubernetes",
  "Docker",
];

export const LAB_LEVELS = ["All", "Easy", "Medium", "Hard"];

export const labsCatalog = [
  {
    slug: "iam-create-user-reallabtestuser",
    title: "Create user reallabtestuser",
    category: "IAM Domains",
    level: "Easy",
    status: "Ready",
    backendSlug: "linux-basics-lab",
    routePath: "/labs/iam-create-user-reallabtestuser",
    points: 10,
    shortDescription:
      "Use the temporary OCI IAM Domains admin user, create user reallabtestuser, then return to the app for real validation.",
    taskObjective:
      "Create a user named reallabtestuser in OCI Identity Domains using the temporary lab user.",
    details: [
      "Click Launch Task.",
      "Use the temporary OCI username and password shown by the app.",
      "Login to OCI Console with the temporary lab user.",
      "Open Identity Domains and create a user named reallabtestuser.",
      "Come back to the app and click Submit.",
      "The app validates directly with OCI.",
    ],
    validationText:
      "The app checks OCI directly to confirm whether reallabtestuser was created successfully. If yes, the task is marked successful and 10 points are awarded.",
    hintText:
      "Tip: Create exactly the username reallabtestuser. Do not terminate the lab until you submit successfully.",
  },
  {
    slug: "iam-scim-provisioning-failure",
    title: "SCIM provisioning failing (Entra → OCI)",
    category: "IAM Domains",
    level: "Medium",
    status: "Ready",
    backendSlug: null,
    routePath: "/scenarios/003",
    points: 10,
    shortDescription:
      "Fix a pre-broken Entra provisioning configuration so the target user provisions into OCI Identity Domains.",
    taskObjective:
      "Repair the broken SCIM provisioning setup in Entra and validate the result from the app.",
    details: [
      "Launch the scenario from the app.",
      "Open the Entra enterprise application provisioning settings.",
      "Fix the pre-broken provisioning issue.",
      "Run provisioning or wait for sync.",
      "Return to the app and click Validate.",
    ],
    validationText:
      "The app validates directly in OCI by checking whether the expected synchronized user exists.",
    hintText:
      "Check Provisioning Mode, Tenant URL, secret token, user/group assignment, and whether provisioning is started.",
  },
  {
    slug: "linux-file-permissions-basics",
    title: "Linux file permissions basics",
    category: "Linux",
    level: "Easy",
    status: "Coming Soon",
    backendSlug: null,
    routePath: null,
    points: 10,
    shortDescription:
      "Practice chmod, chown, and permission troubleshooting steps.",
    taskObjective:
      "Fix a permission issue on a Linux server and validate the result.",
    details: ["This lab is reserved for future Linux scenarios."],
    validationText: "Validation flow will be added later.",
    hintText: "Coming soon.",
  },
  {
    slug: "devops-pipeline-env-check",
    title: "DevOps pipeline environment validation",
    category: "DevOps",
    level: "Medium",
    status: "Coming Soon",
    backendSlug: null,
    routePath: null,
    points: 10,
    shortDescription:
      "Validate pipeline runtime variables and deployment flow.",
    taskObjective:
      "Fix pipeline configuration and validate application deployment.",
    details: ["This lab is reserved for future DevOps scenarios."],
    validationText: "Validation flow will be added later.",
    hintText: "Coming soon.",
  },
  {
    slug: "kubernetes-pod-debug",
    title: "Kubernetes pod debug",
    category: "Kubernetes",
    level: "Hard",
    status: "Coming Soon",
    backendSlug: null,
    routePath: null,
    points: 10,
    shortDescription:
      "Investigate pod failures, restart issues, and logs.",
    taskObjective:
      "Fix a broken pod and validate service recovery.",
    details: ["This lab is reserved for future Kubernetes scenarios."],
    validationText: "Validation flow will be added later.",
    hintText: "Coming soon.",
  },
  {
    slug: "docker-container-recovery",
    title: "Docker container recovery",
    category: "Docker",
    level: "Medium",
    status: "Coming Soon",
    backendSlug: null,
    routePath: null,
    points: 10,
    shortDescription:
      "Recover a failing container and validate the service health.",
    taskObjective:
      "Fix container startup issue and confirm runtime health.",
    details: ["This lab is reserved for future Docker scenarios."],
    validationText: "Validation flow will be added later.",
    hintText: "Coming soon.",
  },
];