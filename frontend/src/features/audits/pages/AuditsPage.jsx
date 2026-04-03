import { useEffect, useMemo, useState } from "react";
import AppLayout from "../../../components/layout/AppLayout";
import { getAuditOverview } from "../services/auditsApi";

export default function AuditsPage() {
  const [data, setData] = useState({
    application_user_audits: [],
    oci_current_users: [],
    oci_console_audits_note: "",
  });
  const [loading, setLoading] = useState(true);
  const [auditTypeFilter, setAuditTypeFilter] = useState("All");
  const [accessStatusFilter, setAccessStatusFilter] = useState("All");
  const [searchText, setSearchText] = useState("");
  const [expandedId, setExpandedId] = useState(null);

  useEffect(() => {
    const loadAudits = async () => {
      try {
        const response = await getAuditOverview();
        setData(response);
      } catch (error) {
        console.error("Failed to load audits:", error);
      } finally {
        setLoading(false);
      }
    };

    loadAudits();
  }, []);

  const filteredApplicationAudits = useMemo(() => {
    return data.application_user_audits.filter((row) => {
      const auditTypeMatch =
        auditTypeFilter === "All" || row.event_type === auditTypeFilter;
      const statusMatch =
        accessStatusFilter === "All" ||
        row.application_access_logs === accessStatusFilter;
      const searchMatch =
        !searchText ||
        JSON.stringify(row).toLowerCase().includes(searchText.toLowerCase());

      return auditTypeMatch && statusMatch && searchMatch;
    });
  }, [data.application_user_audits, auditTypeFilter, accessStatusFilter, searchText]);

  return (
    <AppLayout
      title="Audits"
      subtitle="Persistent application audits and current OCI users"
    >
      <div className="dashboard-panel">
        <div className="audits-toolbar">
          <div>
            <h2 style={{ marginTop: 0 }}>Application User Audits</h2>
            <p className="labs-header-text">
              Persistent application-side logs with filter and expand support.
            </p>
          </div>

          <div className="audits-filters">
            <select
              className="difficulty-select"
              value={auditTypeFilter}
              onChange={(e) => setAuditTypeFilter(e.target.value)}
            >
              <option value="All">All Event Types</option>
              <option value="APPLICATION">APPLICATION</option>
              <option value="APPLICATION_LOGIN">APPLICATION_LOGIN</option>
            </select>

            <select
              className="difficulty-select"
              value={accessStatusFilter}
              onChange={(e) => setAccessStatusFilter(e.target.value)}
            >
              <option value="All">All Results</option>
              <option value="SUCCESS">SUCCESS</option>
              <option value="FAILED">FAILED</option>
            </select>

            <input
              className="audit-search-input"
              placeholder="Search logs..."
              value={searchText}
              onChange={(e) => setSearchText(e.target.value)}
            />
          </div>
        </div>

        {loading ? <p>Loading...</p> : null}

        <div className="table-wrap">
          <table className="data-table audit-table">
            <thead>
              <tr>
                <th>User Created Time (UTC)</th>
                <th>User Created Time (IST)</th>
                <th>Created By</th>
                <th>Created Username</th>
                <th>Lab Name</th>
                <th>Lab End Time</th>
                <th>Event Type</th>
                <th>Application Access Logs</th>
                <th>Event Name</th>
                <th>Actions Performed by the User</th>
                <th>Details</th>
              </tr>
            </thead>
            <tbody>
              {filteredApplicationAudits.map((row) => (
                <>
                  <tr key={row.id}>
                    <td>{row.user_created_time_utc}</td>
                    <td>{row.user_created_time_ist}</td>
                    <td>{row.created_by}</td>
                    <td>{row.created_username}</td>
                    <td>{row.lab_name}</td>
                    <td>{row.lab_end_time}</td>
                    <td>{row.event_type}</td>
                    <td>{row.application_access_logs}</td>
                    <td>{row.event_name}</td>
                    <td>{row.actions_performed_by_user}</td>
                    <td>
                      <button
                        className="details-toggle-btn"
                        onClick={() =>
                          setExpandedId(expandedId === row.id ? null : row.id)
                        }
                      >
                        {expandedId === row.id ? "Hide" : "Expand"}
                      </button>
                    </td>
                  </tr>

                  {expandedId === row.id ? (
                    <tr className="details-row">
                      <td colSpan="11">
                        <pre className="details-pre">
                          {JSON.stringify(row.details || {}, null, 2)}
                        </pre>
                      </td>
                    </tr>
                  ) : null}
                </>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      <div className="dashboard-panel" style={{ marginTop: "24px" }}>
        <h2>Current OCI Users</h2>
        <p className="labs-header-text">
          This section uses the Identity Domains Users API and requested attributes where available.
        </p>

        <div className="table-wrap">
          <table className="data-table audit-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>User Created Time</th>
                <th>Last Modified Time</th>
                <th>Created By</th>
                <th>Last Modified By</th>
                <th>Created Username</th>
                <th>Display Name</th>
                <th>Active</th>
                <th>Emails</th>
                <th>User Group</th>
                <th>User Access Level</th>
                <th>Home Region</th>
                <th>Event Type</th>
                <th>Details</th>
              </tr>
            </thead>
            <tbody>
              {data.oci_current_users.map((row, index) => (
                <>
                  <tr key={`oci-${index}`}>
                    <td>{row.id}</td>
                    <td>{row.user_created_time}</td>
                    <td>{row.last_modified_time}</td>
                    <td>{row.created_by}</td>
                    <td>{row.last_modified_by}</td>
                    <td>{row.created_username}</td>
                    <td>{row.display_name}</td>
                    <td>{String(row.active)}</td>
                    <td>{row.emails}</td>
                    <td>{row.user_group}</td>
                    <td>{row.user_access_level}</td>
                    <td>{row.home_region}</td>
                    <td>{row.event_type}</td>
                    <td>
                      <button
                        className="details-toggle-btn"
                        onClick={() =>
                          setExpandedId(expandedId === `oci-${index}` ? null : `oci-${index}`)
                        }
                      >
                        {expandedId === `oci-${index}` ? "Hide" : "Expand"}
                      </button>
                    </td>
                  </tr>

                  {expandedId === `oci-${index}` ? (
                    <tr className="details-row">
                      <td colSpan="14">
                        <pre className="details-pre">
                          {JSON.stringify(row.details || {}, null, 2)}
                        </pre>
                      </td>
                    </tr>
                  ) : null}
                </>
              ))}
            </tbody>
          </table>
        </div>

        <div className="audit-note-box">
          {data.oci_console_audits_note}
        </div>
      </div>
    </AppLayout>
  );
}