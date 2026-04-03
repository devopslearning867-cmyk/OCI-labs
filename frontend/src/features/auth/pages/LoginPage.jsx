import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { loginWithPassword } from "../services/authApi";
import { saveAuthSession } from "../../../utils/storage";
import "../../../styles/login.css";

export default function LoginPage() {
  const navigate = useNavigate();

  const [formData, setFormData] = useState({
    username: "",
    password: "",
  });

  const [loading, setLoading] = useState(false);
  const [errorMessage, setErrorMessage] = useState("");

  const handleInputChange = (event) => {
    const { name, value } = event.target;

    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const handlePasswordLogin = async (event) => {
    event.preventDefault();
    setLoading(true);
    setErrorMessage("");

    try {
      const data = await loginWithPassword(formData);
      saveAuthSession(data);
      navigate("/dashboard");
    } catch (error) {
      setErrorMessage(
        error?.response?.data?.detail || "Login failed. Check username and password."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="login-page">
      <div className="login-shell">
        <div className="login-left-panel">
          <div className="brand-wrap">
            <div className="brand-badge">REAL LABS</div>
            <h1>Enterprise Learning Labs</h1>
            <p>
              Clean, scalable learning platform for DevOps, IAM, cloud,
              and troubleshooting practice.
            </p>

            <ul className="feature-list">
              <li>Secure login flow</li>
              <li>Enterprise-style dashboard</li>
              <li>Ready for labs, tasks, and profile modules</li>
            </ul>
          </div>
        </div>

        <div className="login-right-panel">
          <form className="login-card" onSubmit={handlePasswordLogin}>
            <div className="login-header">
              <h2>Sign in</h2>
              <p>Access your RealLabs workspace</p>
            </div>

            <label htmlFor="username">Username</label>
            <input
              id="username"
              name="username"
              type="text"
              placeholder="Enter username"
              value={formData.username}
              onChange={handleInputChange}
              autoComplete="username"
              required
            />

            <label htmlFor="password">Password</label>
            <input
              id="password"
              name="password"
              type="password"
              placeholder="Enter password"
              value={formData.password}
              onChange={handleInputChange}
              autoComplete="current-password"
              required
            />

            {errorMessage ? (
              <div className="error-message">{errorMessage}</div>
            ) : null}

            <button className="login-btn" type="submit" disabled={loading}>
              {loading ? "Signing in..." : "Login"}
            </button>

            <div className="login-note">
              Google login will be added later.
            </div>
          </form>
        </div>
      </div>
    </div>
  );
}