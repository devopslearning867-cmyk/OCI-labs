import AppLayout from "../../../components/layout/AppLayout";
import { getCurrentUser } from "../../../utils/storage";

export default function DashboardPage() {
  const user = getCurrentUser();

  return (
    <AppLayout
      title="Dashboard"
      subtitle={`Welcome back, ${user?.username || user?.email || "User"}`}
    >
      <div className="dashboard-grid">
        <div className="dashboard-card">
          <h3>Total Labs</h3>
          <p className="dashboard-value">12</p>
          <span className="dashboard-meta">Available learning labs</span>
        </div>

        <div className="dashboard-card">
          <h3>Tasks Assigned</h3>
          <p className="dashboard-value">5</p>
          <span className="dashboard-meta">Pending activities</span>
        </div>

        <div className="dashboard-card">
          <h3>User</h3>
          <p className="dashboard-value">{user?.username || "Admin"}</p>
          <span className="dashboard-meta">Current signed-in account</span>
        </div>
      </div>

      <div className="dashboard-panel">
        <h2>Overview</h2>
        <p>
          Your enterprise dashboard layout is ready. Labs, Tasks, and Profile
          pages are connected from the sidebar.
        </p>
      </div>
    </AppLayout>
  );
}