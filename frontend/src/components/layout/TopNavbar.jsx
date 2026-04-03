import { useEffect, useState } from "react";
import { clearAuthSession, getCurrentUser } from "../../utils/storage";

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

export default function TopNavbar({ title, subtitle }) {
  const user = getCurrentUser();
  const [theme, setTheme] = useState(localStorage.getItem("app_theme") || "light");
  const [clock, setClock] = useState(new Date());

  useEffect(() => {
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem("app_theme", theme);
  }, [theme]);

  useEffect(() => {
    const timer = setInterval(() => setClock(new Date()), 1000);
    return () => clearInterval(timer);
  }, []);

  const handleLogout = () => {
    clearAuthSession();
    window.location.href = "/";
  };

  return (
    <header className="top-navbar">
      <div>
        <h1 className="top-navbar-title">{title}</h1>
        <p className="top-navbar-subtitle">{subtitle}</p>
      </div>

      <div className="top-navbar-actions">
        <div className="clock-chip">
          <strong>IST:</strong> {formatIst(clock)}
        </div>

        <div className="clock-chip">
          <strong>US Pacific:</strong> {formatPacific(clock)}
        </div>

        <button
          className="theme-toggle-btn"
          onClick={() => setTheme(theme === "light" ? "dark" : "light")}
        >
          {theme === "light" ? "Dark Mode" : "Light Mode"}
        </button>

        <div className="user-chip">
          {user?.username || user?.email || "User"}
        </div>

        <button className="logout-btn" onClick={handleLogout}>
          Logout
        </button>
      </div>
    </header>
  );
}