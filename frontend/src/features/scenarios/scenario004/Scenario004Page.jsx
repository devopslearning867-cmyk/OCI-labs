import { useState } from "react";
import AppLayout from "../../../components/layout/AppLayout";
import { createServiceUser } from "./scenario004Api";

export default function Scenario004Page() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleCreate = async () => {
    setLoading(true);
    try {
      const res = await createServiceUser();
      setResult(res);
    } catch (err) {
      alert(
        err?.response?.data?.detail ||
        err?.response?.data?.message ||
        "Failed to create service user"
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <AppLayout
      title="Scenario 004"
      subtitle="Create OCI Service User (All Capabilities Disabled)"
    >
      <div className="dashboard-panel">
        <h2>Create Service User</h2>

        <ul className="lab-steps-list">
          <li>serviceUser must be TRUE</li>
          <li>All capabilities must be FALSE</li>
          <li>No console login allowed</li>
        </ul>

        <button
          onClick={handleCreate}
          className="task-primary-btn"
          disabled={loading}
        >
          {loading ? "Creating..." : "Create Service User"}
        </button>

        {result && (
          <div className="validation-box success" style={{ marginTop: "20px" }}>
            <div><strong>Status:</strong> SUCCESS</div>
            <div><strong>Username:</strong> {result.username}</div>
            <div><strong>User ID:</strong> {result.user_id}</div>
          </div>
        )}
      </div>
    </AppLayout>
  );
}