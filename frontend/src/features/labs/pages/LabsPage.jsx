import { useMemo, useState } from "react";
import { Link } from "react-router-dom";
import AppLayout from "../../../components/layout/AppLayout";
import {
  LAB_CATEGORIES,
  LAB_LEVELS,
  labsCatalog,
} from "../data/labsCatalog";

export default function LabsPage() {
  const [selectedCategory, setSelectedCategory] = useState("All");
  const [selectedLevel, setSelectedLevel] = useState("All");

  const filteredLabs = useMemo(() => {
    return labsCatalog.filter((lab) => {
      const categoryMatch =
        selectedCategory === "All" || lab.category === selectedCategory;
      const levelMatch =
        selectedLevel === "All" || lab.level === selectedLevel;

      return categoryMatch && levelMatch;
    });
  }, [selectedCategory, selectedLevel]);

  return (
    <AppLayout
      title="Labs"
      subtitle="Browse IAM Domains, Linux, DevOps, Kubernetes, and Docker tasks"
    >
      <div className="dashboard-panel">
        <div className="labs-header-row">
          <div>
            <h2 style={{ marginTop: 0, marginBottom: "8px" }}>Available Labs</h2>
            <p className="labs-header-text">
              Choose category and difficulty, then open the task details.
            </p>
          </div>

          <div className="labs-filter-box">
            <label className="filter-label" htmlFor="difficulty">
              Level
            </label>
            <select
              id="difficulty"
              className="difficulty-select"
              value={selectedLevel}
              onChange={(event) => setSelectedLevel(event.target.value)}
            >
              {LAB_LEVELS.map((level) => (
                <option key={level} value={level}>
                  {level}
                </option>
              ))}
            </select>
          </div>
        </div>

        <div className="labs-category-row">
          {LAB_CATEGORIES.map((category) => (
            <button
              key={category}
              className={
                selectedCategory === category
                  ? "category-chip active"
                  : "category-chip"
              }
              onClick={() => setSelectedCategory(category)}
            >
              {category}
            </button>
          ))}
        </div>

        <div className="labs-list">
          {filteredLabs.map((lab) => (
            <div key={lab.slug} className="lab-card">
              <div className="lab-card-top">
                <div>
                  <h3 className="lab-card-title">{lab.title}</h3>
                  <p className="lab-card-summary">{lab.shortDescription}</p>
                </div>

                <span
                  className={
                    lab.status === "Ready"
                      ? "lab-status-badge ready"
                      : "lab-status-badge coming"
                  }
                >
                  {lab.status}
                </span>
              </div>

              <div className="lab-card-meta">
                <span className="lab-meta-pill">{lab.category}</span>
                <span className="lab-meta-pill">{lab.level}</span>
                <span className="lab-meta-pill">{lab.points} Points</span>
              </div>

              <div className="lab-card-footer">
                {lab.status === "Ready" && lab.routePath ? (
                  <Link className="open-task-btn" to={lab.routePath}>
                    Open Task
                  </Link>
                ) : (
                  <button className="open-task-btn disabled" disabled>
                    Coming Soon
                  </button>
                )}
              </div>
            </div>
          ))}
        </div>
      </div>
    </AppLayout>
  );
}