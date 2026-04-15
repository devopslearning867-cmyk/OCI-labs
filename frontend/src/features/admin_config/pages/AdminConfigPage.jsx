import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import AppLayout from "../../../components/layout/AppLayout";
import {
  getAdminConfigSettings,
  saveAdminConfigSettings,
} from "../services/adminConfigApi";
import {
  clearAdminConfigToken,
  getAdminConfigToken,
} from "../../../utils/adminConfigSession";

export default function AdminConfigPage() {
  const navigate = useNavigate();
  const [settingsData, setSettingsData] = useState(null);
  const [formValues, setFormValues] = useState({});
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    const token = getAdminConfigToken();

    if (!token) {
      window.location.href = "/admin-config/login";
      return;
    }

    const loadSettings = async () => {
      try {
        const result = await getAdminConfigSettings();
        setSettingsData(result);

        const initialValues = {};
        result.sections.forEach((section) => {
          section.fields.forEach((field) => {
            initialValues[field.key] = field.value ?? "";
          });
        });
        setFormValues(initialValues);
      } catch (error) {
        clearAdminConfigToken();
        window.location.href = "/admin-config/login";
      } finally {
        setLoading(false);
      }
    };

    loadSettings();
  }, [navigate]);

  const handleFieldChange = (key, value) => {
    setFormValues((prev) => ({
      ...prev,
      [key]: value,
    }));
  };

  const handleSave = async () => {
    setSaving(true);
    try {
      const result = await saveAdminConfigSettings(formValues);
      setSettingsData(result);

      const refreshedValues = {};
      result.sections.forEach((section) => {
        section.fields.forEach((field) => {
          refreshedValues[field.key] = field.value ?? "";
        });
      });
      setFormValues(refreshedValues);

      alert("Settings saved successfully.");
    } catch (error) {
      alert(
        error?.response?.data?.detail ||
          "Failed to save settings."
      );
    } finally {
      setSaving(false);
    }
  };

  const handleLogout = () => {
    clearAdminConfigToken();
    window.location.href = "/dashboard";
  };

  return (
    <AppLayout
      title="Admin Configuration"
      subtitle="Edit .env-backed settings from the UI"
    >
      <div className="dashboard-panel">
        <h2>Runtime Configuration</h2>
        <p>
          OCI-related fields apply immediately. Django core settings like SECRET_KEY,
          DEBUG, and ALLOWED_HOSTS require backend restart after saving.
        </p>

        {loading ? <p>Loading settings...</p> : null}

        {!loading && settingsData ? (
          <>
            {settingsData.sections.map((section) => (
              <div
                key={section.name}
                className="dashboard-panel"
                style={{ marginTop: "20px", padding: "20px" }}
              >
                <h3 style={{ marginTop: 0 }}>{section.name}</h3>

                <div
                  style={{
                    display: "grid",
                    gridTemplateColumns: "repeat(2, minmax(0, 1fr))",
                    gap: "16px",
                  }}
                >
                  {section.fields.map((field) => (
                    <div key={field.key}>
                      <label className="filter-label">
                        {field.label}
                        {field.restart_required ? " • restart required" : " • live"}
                      </label>

                      {field.type === "boolean" ? (
                        <select
                          className="difficulty-select"
                          value={formValues[field.key] ?? ""}
                          onChange={(e) => handleFieldChange(field.key, e.target.value)}
                        >
                          <option value="True">True</option>
                          <option value="False">False</option>
                        </select>
                      ) : (
                        <input
                          className="difficulty-select"
                          type={field.type === "password" ? "password" : "text"}
                          value={formValues[field.key] ?? ""}
                          onChange={(e) => handleFieldChange(field.key, e.target.value)}
                        />
                      )}

                      <div style={{ marginTop: "6px", color: "#64748b", fontSize: "12px" }}>
                        {field.description}
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            ))}

            <div className="lab-detail-actions">
              <button className="task-primary-btn" onClick={handleSave} disabled={saving}>
                {saving ? "Saving..." : "Save Settings"}
              </button>

              <button className="task-secondary-btn" onClick={handleLogout}>
                Close Admin Config
              </button>
            </div>
          </>
        ) : null}
      </div>
    </AppLayout>
  );
}