import AppLayout from "../../../components/layout/AppLayout";
import { getCurrentUser } from "../../../utils/storage";

export default function ProfilePage() {
  const user = getCurrentUser();

  return (
    <AppLayout
      title="Profile"
      subtitle="View account and learning profile details"
    >
      <div className="dashboard-grid">
        <div className="dashboard-card">
          <h3>Username</h3>
          <p className="dashboard-value">{user?.username || "N/A"}</p>
          <span className="dashboard-meta">Current login account</span>
        </div>

        <div className="dashboard-card">
          <h3>Email</h3>
          <p className="dashboard-value">{user?.email || "Not Available"}</p>
          <span className="dashboard-meta">Registered email address</span>
        </div>

        <div className="dashboard-card">
          <h3>Role</h3>
          <p className="dashboard-value">Learner</p>
          <span className="dashboard-meta">Default user role</span>
        </div>
      </div>

      <div className="dashboard-panel">
        <h2>Profile Summary</h2>
        <p>
          This section will later show progress, completed labs, achievements,
          and account settings.
        </p>
      </div>
    </AppLayout>
  );
}