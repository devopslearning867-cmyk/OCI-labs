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
    slug: "iam-service-user-lab",
    title: "Create OCI User (serviceUser false, all capabilities false)",
    category: "IAM Domains",
    level: "Medium",
    status: "Ready",
    backendSlug: "service-user-lab",
    routePath: "/labs/iam-service-user-lab",
    points: 10,
    shortDescription:
      "Create a real OCI user where serviceUser is false and all capability flags are false.",
    taskObjective:
      "Use the app to create a real OCI user with serviceUser=false and every capability flag set to false.",
    details: [
      "Click Launch Task.",
      "The application calls OCI Identity Domains and creates the real user.",
      "Review the returned OCI user details in the app.",
      "Click Submit to validate serviceUser=false and all capability flags=false.",
      "Click Terminate to delete the user from OCI.",
    ],
    validationText:
      "The app validates directly in OCI that the created user exists, serviceUser=false, and every capability flag is false.",
    hintText:
      "This lab creates the user directly through OCI API. You do not need to create the user manually in OCI Console.",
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