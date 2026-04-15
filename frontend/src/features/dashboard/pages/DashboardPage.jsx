import { Link } from "react-router-dom";
import AppLayout from "../../../components/layout/AppLayout";

export default function DashboardPage() {
  const cards = [
    {
      title: "Labs",
      value: "IAM + Platform",
      description: "Open learning labs and validate actions against OCI.",
      path: "/labs",
      buttonText: "Open Labs",
    },
    {
      title: "Audits",
      value: "Logs + Current OCI Users",
      description: "Review application audits and OCI user details.",
      path: "/audits",
      buttonText: "Open Audits",
    },
    {
      title: "Tasks",
      value: "Work Items",
      description: "Open task-related sections of the application.",
      path: "/tasks",
      buttonText: "Open Tasks",
    },
  ];

  return (
    <AppLayout
      title="Dashboard"
      subtitle="Welcome to RealLabs"
    >
      <div className="dashboard-grid">
        {cards.map((card) => (
          <div key={card.title} className="dashboard-card">
            <h3>{card.title}</h3>
            <p className="dashboard-value">{card.value}</p>
            <p className="dashboard-meta">{card.description}</p>
            <div className="lab-detail-actions">
              <Link className="open-task-btn" to={card.path}>
                {card.buttonText}
              </Link>
            </div>
          </div>
        ))}
      </div>

      <div className="dashboard-panel">
        <h2>Admin User</h2>
        <p>
          Open admin-only runtime configuration. This page lets you edit OCI and
          app environment values from the UI instead of editing the .env file manually.
        </p>

        <div className="lab-detail-actions">
          <Link className="open-task-btn" to="/admin-config/login">
            Open Admin User
          </Link>
        </div>
      </div>
    </AppLayout>
  );
}