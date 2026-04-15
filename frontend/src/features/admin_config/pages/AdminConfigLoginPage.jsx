import { useState } from "react";
import AppLayout from "../../../components/layout/AppLayout";
import { loginAdminConfig } from "../services/adminConfigApi";
import { setAdminConfigToken } from "../../../utils/adminConfigSession";

export default function AdminConfigLoginPage() {
  const [username, setUsername] = useState("venu");
  const [password, setPassword] = useState("venu@2026");
  const [loading, setLoading] = useState(false);

  const handleLogin = async (event) => {
    event.preventDefault();
    setLoading(true);

    try {
      const result = await loginAdminConfig(username, password);
      setAdminConfigToken(result.admin_token);

      // force redirect after successful login
      window.location.href = "/admin-config";
    } catch (error) {
      alert(
        error?.response?.data?.detail ||
          "Admin login failed."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <AppLayout
      title="Admin User"
      subtitle="Enter admin credentials"
    >
      <div className="dashboard-panel" style={{ maxWidth: "680px" }}>
        <h2>Admin Login</h2>

        <form onSubmit={handleLogin}>
          <div style={{ display: "grid", gap: "16px", marginTop: "20px" }}>
            <div>
              <label className="filter-label">Username</label>
              <input
                className="difficulty-select"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
              />
            </div>

            <div>
              <label className="filter-label">Password</label>
              <input
                className="difficulty-select"
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
              />
            </div>
          </div>

          <div className="lab-detail-actions">
            <button className="task-primary-btn" type="submit" disabled={loading}>
              {loading ? "Opening..." : "Open Admin Config"}
            </button>
          </div>
        </form>
      </div>
    </AppLayout>
  );
}