import { useEffect, useState } from "react";
import AppLayout from "../../../components/layout/AppLayout";
import {
  getScenario003Status,
  launchScenario003,
  validateScenario003,
  terminateScenario003,
} from "./scenario003Api";
import { scenario003Info } from "./scenario003Data";

export default function Scenario003Page() {
  const [statusData, setStatusData] = useState(null);
  const [validationData, setValidationData] = useState(null);
  const [loadingAction, setLoadingAction] = useState("");

  const loadStatus = async () => {
    try {
      const result = await getScenario003Status();
      setStatusData(result);
    } catch (error) {
      console.error("Failed to load Scenario003 status:", error);
    }
  };

  useEffect(() => {
    loadStatus();
  }, []);

  const handleLaunch = async () => {
    setLoadingAction("launch");
    try {
      const result = await launchScenario003();
      setStatusData(result);
      setValidationData(null);
    } catch (error) {
      alert(
        error?.response?.data?.detail ||
          error?.response?.data?.message ||
          "Failed to launch scenario."
      );
    } finally {
      setLoadingAction("");
    }
  };

  const handleValidate = async () => {
    setLoadingAction("validate");
    try {
      const result = await validateScenario003();
      setValidationData(result);
    } catch (error) {
      alert(
        error?.response?.data?.detail ||
          error?.response?.data?.message ||
          "Failed to validate scenario."
      );
    } finally {
      setLoadingAction("");
    }
  };

  const handleTerminate = async () => {
    setLoadingAction("terminate");
    try {
      const result = await terminateScenario003();
      alert(result.message);
      setValidationData(null);
      await loadStatus();
    } catch (error) {
      alert(
        error?.response?.data?.detail ||
          error?.response?.data?.message ||
          "Failed to terminate scenario."
      );
    } finally {
      setLoadingAction("");
    }
  };

  return (
    <AppLayout
      title="Scenario 003"
      subtitle="SCIM Provisioning Failing: Entra → OCI Identity Domains"
    >
      <div className="dashboard-panel">
        <h2>{scenario003Info.title}</h2>
        <p>{scenario003Info.summary}</p>

        <h3>Target username</h3>
        <p>{scenario003Info.targetUsername}</p>

        <h3>What to check</h3>
        <ol className="lab-steps-list">
          {scenario003Info.checks.map((item) => (
            <li key={item}>{item}</li>
          ))}
        </ol>

        <div className="lab-detail-actions">
          <button className="task-primary-btn" onClick={handleLaunch}>
            {loadingAction === "launch" ? "Launching..." : "Launch Scenario"}
          </button>

          <button className="task-success-btn" onClick={handleValidate}>
            {loadingAction === "validate" ? "Validating..." : "Validate"}
          </button>

          <button className="task-danger-btn" onClick={handleTerminate}>
            {loadingAction === "terminate" ? "Terminating..." : "Terminate"}
          </button>
        </div>
      </div>

      {statusData ? (
        <div className="dashboard-panel" style={{ marginTop: "24px" }}>
          <h2>Scenario Status</h2>
          <pre className="details-pre">
            {JSON.stringify(statusData, null, 2)}
          </pre>
        </div>
      ) : null}

      {validationData ? (
        <div className="dashboard-panel" style={{ marginTop: "24px" }}>
          <h2>Validation Result</h2>
          <div
            className={
              validationData.success
                ? "validation-box success"
                : "validation-box failed"
            }
          >
            <div>
              <strong>Status:</strong> {validationData.verification_status}
            </div>
            <div style={{ marginTop: "8px" }}>{validationData.message}</div>
            <div style={{ marginTop: "8px" }}>
              <strong>Points Awarded:</strong> {validationData.points_awarded}
            </div>
          </div>
        </div>
      ) : null}
    </AppLayout>
  );
}