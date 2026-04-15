import { useEffect, useMemo, useState } from "react";
import { Link, useParams } from "react-router-dom";
import AppLayout from "../../../components/layout/AppLayout";
import HintModal from "../../../components/common/HintModal";
import { labsCatalog } from "../data/labsCatalog";
import {
  getLabStatus,
  startLab,
  submitLab,
  terminateLab,
} from "../services/labsApi";

function formatIst(date) {
  return new Intl.DateTimeFormat("en-GB", {
    dateStyle: "medium",
    timeStyle: "medium",
    timeZone: "Asia/Kolkata",
  }).format(date);
}

function formatPacific(date) {
  return new Intl.DateTimeFormat("en-GB", {
    dateStyle: "medium",
    timeStyle: "medium",
    timeZone: "America/Los_Angeles",
  }).format(date);
}

function getRemainingSeconds(expiresAt) {
  if (!expiresAt) return 0;
  const end = new Date(expiresAt).getTime();
  const now = Date.now();
  return Math.max(0, Math.floor((end - now) / 1000));
}

function formatRemaining(seconds) {
  const mins = Math.floor(seconds / 60);
  const secs = seconds % 60;
  return `${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;
}

export default function LabDetailsPage() {
  const { labSlug } = useParams();

  const lab = useMemo(() => {
    return labsCatalog.find((item) => item.slug === labSlug);
  }, [labSlug]);

  const [launchResult, setLaunchResult] = useState(null);
  const [submitResult, setSubmitResult] = useState(null);
  const [actionLoading, setActionLoading] = useState("");
  const [clockIst, setClockIst] = useState(new Date());
  const [clockPacific, setClockPacific] = useState(new Date());
  const [remainingSeconds, setRemainingSeconds] = useState(0);
  const [hintOpen, setHintOpen] = useState(false);

  useEffect(() => {
    const intervalId = setInterval(() => {
      const now = new Date();
      setClockIst(now);
      setClockPacific(now);

      if (launchResult?.expires_at) {
        setRemainingSeconds(getRemainingSeconds(launchResult.expires_at));
      }
    }, 1000);

    return () => clearInterval(intervalId);
  }, [launchResult]);

  useEffect(() => {
    const loadExistingStatus = async () => {
      if (!lab?.backendSlug || lab.status !== "Ready") {
        return;
      }

      try {
        const status = await getLabStatus(lab.backendSlug);
        if (status?.session_status === "STARTED") {
          setLaunchResult(status);
          setRemainingSeconds(getRemainingSeconds(status.expires_at));
        } else {
          setLaunchResult(null);
          setRemainingSeconds(0);
        }
      } catch (error) {
        console.error("Status check failed:", error);
      }
    };

    loadExistingStatus();
  }, [lab]);

  if (!lab) {
    return (
      <AppLayout title="Lab Not Found" subtitle="This task does not exist">
        <div className="dashboard-panel">
          <h2>Lab not found</h2>
          <p>The requested task was not found in the catalog.</p>
          <Link className="open-task-btn" to="/labs">
            Back to Labs
          </Link>
        </div>
      </AppLayout>
    );
  }

  const handleStartLab = async () => {
    if (!lab.backendSlug) {
      alert("This task is not active yet.");
      return;
    }

    setActionLoading("start");
    setSubmitResult(null);

    try {
      const result = await startLab(lab.backendSlug);
      setLaunchResult(result);
      setRemainingSeconds(getRemainingSeconds(result.expires_at));
    } catch (error) {
      alert(
        error?.response?.data?.detail ||
          error?.response?.data?.message ||
          "Failed to start task."
      );
    } finally {
      setActionLoading("");
    }
  };

  const handleSubmitLab = async () => {
    if (!lab.backendSlug) return;

    setActionLoading("submit");

    try {
      const result = await submitLab(lab.backendSlug);
      setSubmitResult(result);
    } catch (error) {
      alert(
        error?.response?.data?.detail ||
          error?.response?.data?.message ||
          "Failed to submit task."
      );
    } finally {
      setActionLoading("");
    }
  };

  const handleTerminateLab = async () => {
    if (!lab.backendSlug) return;

    setActionLoading("terminate");

    try {
      const result = await terminateLab(lab.backendSlug);
      alert(result.message);
      setLaunchResult(null);
      setSubmitResult(null);
      setRemainingSeconds(0);
    } catch (error) {
      alert(
        error?.response?.data?.detail ||
          error?.response?.data?.message ||
          "Failed to terminate task."
      );
    } finally {
      setActionLoading("");
    }
  };

  return (
    <AppLayout
      title={lab.title}
      subtitle={`${lab.category} • ${lab.level} • ${lab.points} Points`}
    >
      <HintModal
        isOpen={hintOpen}
        onClose={() => setHintOpen(false)}
        title="Task Hint"
        content={lab.hintText}
      />

      <div className="dashboard-panel">
        <div className="lab-details-header">
          <div>
            <h2 style={{ marginTop: 0 }}>{lab.title}</h2>
            <p className="lab-card-summary">{lab.shortDescription}</p>
          </div>

          <div className="lab-top-actions">
            <span
              className={
                lab.status === "Ready"
                  ? "lab-status-badge ready"
                  : "lab-status-badge coming"
              }
            >
              {lab.status}
            </span>

            <button
              className="task-secondary-btn"
              onClick={() => setHintOpen(true)}
            >
              Hint
            </button>
          </div>
        </div>

        <div className="lab-detail-section">
          <h3>Task Objective</h3>
          <p>{lab.taskObjective}</p>
        </div>

        <div className="lab-detail-section">
          <h3>Task Steps</h3>
          <ol className="lab-steps-list">
            {lab.details.map((step, index) => (
              <li key={index}>{step}</li>
            ))}
          </ol>
        </div>

        <div className="lab-detail-section">
          <h3>Validation</h3>
          <p>{lab.validationText}</p>
        </div>

        <div className="lab-detail-actions">
          {!launchResult ? (
            <button
              className="task-primary-btn"
              onClick={handleStartLab}
              disabled={actionLoading === "start" || lab.status !== "Ready"}
            >
              {actionLoading === "start" ? "Launching..." : "Launch Task"}
            </button>
          ) : (
            <div className="task-running-badge">Lab Running</div>
          )}

          <Link className="task-secondary-btn" to="/labs">
            Back to Labs
          </Link>
        </div>
      </div>

      {launchResult ? (
        <div className="dashboard-panel" style={{ marginTop: "24px" }}>
          <h2>Active Task Session</h2>
          <p>{launchResult.message}</p>

          <div className="lab-timer-grid">
            <div className="lab-info-box">
              <strong>Remaining Time</strong>
              <div className="lab-timer-value">{formatRemaining(remainingSeconds)}</div>
            </div>

            <div className="lab-info-box">
              <strong>Current IST</strong>
              <div className="lab-info-value">{formatIst(clockIst)}</div>
            </div>

            <div className="lab-info-box">
              <strong>Current US Pacific</strong>
              <div className="lab-info-value">{formatPacific(clockPacific)}</div>
            </div>

            <div className="lab-info-box">
              <strong>Expires At</strong>
              <div className="lab-info-value">
                IST: {formatIst(new Date(launchResult.expires_at))}
                <br />
                US Pacific: {formatPacific(new Date(launchResult.expires_at))}
              </div>
            </div>
          </div>

          <div className="lab-credentials-grid">
            <div className="lab-info-box">
              <strong>OCI Username</strong>
              <div className="lab-info-value">{launchResult.oci_username || "N/A"}</div>
            </div>

            <div className="lab-info-box">
              <strong>OCI User ID</strong>
              <div className="lab-info-value">{launchResult.oci_user_id || "N/A"}</div>
            </div>

            <div className="lab-info-box">
              <strong>Console URL</strong>
              <div className="lab-info-value">
                {launchResult.console_url ? (
                  <a href={launchResult.console_url} target="_blank" rel="noreferrer">
                    {launchResult.console_url}
                  </a>
                ) : (
                  "N/A"
                )}
              </div>
            </div>

            <div className="lab-info-box">
              <strong>Task Target User</strong>
              <div className="lab-info-value">
                {launchResult.task_target_username || "N/A"}
              </div>
            </div>
          </div>

          <div className="task-hint-box">
            {launchResult.note ||
              "Complete the task and click Submit to validate."}
          </div>

          {launchResult.resource_preview &&
          Object.keys(launchResult.resource_preview).length > 0 ? (
            <div className="dashboard-panel" style={{ marginTop: "24px", padding: "18px" }}>
              <h3 style={{ marginTop: 0 }}>OCI Resource Preview</h3>
              <pre className="details-pre">
                {JSON.stringify(launchResult.resource_preview, null, 2)}
              </pre>
            </div>
          ) : null}

          <div className="lab-detail-actions">
            <button
              className="task-success-btn"
              onClick={handleSubmitLab}
              disabled={actionLoading === "submit"}
            >
              {actionLoading === "submit" ? "Validating..." : "Submit"}
            </button>

            <button
              className="task-danger-btn"
              onClick={handleTerminateLab}
              disabled={actionLoading === "terminate"}
            >
              {actionLoading === "terminate" ? "Terminating..." : "Terminate"}
            </button>
          </div>
        </div>
      ) : null}

      {submitResult ? (
        <div className="dashboard-panel" style={{ marginTop: "24px" }}>
          <h2>Validation Result</h2>

          <div
            className={
              submitResult.success
                ? "validation-box success"
                : "validation-box failed"
            }
          >
            <div>
              <strong>Status:</strong> {submitResult.verification_status}
            </div>
            <div style={{ marginTop: "8px" }}>{submitResult.message}</div>
            <div style={{ marginTop: "8px" }}>
              <strong>Points Awarded:</strong> {submitResult.points_awarded}
            </div>
          </div>
        </div>
      ) : null}
    </AppLayout>
  );
}