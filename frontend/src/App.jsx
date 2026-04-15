import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import LoginPage from "./features/auth/pages/LoginPage";
import DashboardPage from "./features/dashboard/pages/DashboardPage";
import LabsPage from "./features/labs/pages/LabsPage";
import LabDetailsPage from "./features/labs/pages/LabDetailsPage";
import TasksPage from "./features/tasks/pages/TasksPage";
import ProfilePage from "./features/profile/pages/ProfilePage";
import AuditsPage from "./features/audits/pages/AuditsPage";
import AdminConfigLoginPage from "./features/admin_config/pages/AdminConfigLoginPage";
import AdminConfigPage from "./features/admin_config/pages/AdminConfigPage";
import ProtectedRoute from "./components/common/ProtectedRoute";
import "./styles/global.css";
import "./styles/login.css";

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<LoginPage />} />

        <Route
          path="/dashboard"
          element={
            <ProtectedRoute>
              <DashboardPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/labs"
          element={
            <ProtectedRoute>
              <LabsPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/labs/:labSlug"
          element={
            <ProtectedRoute>
              <LabDetailsPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/tasks"
          element={
            <ProtectedRoute>
              <TasksPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/profile"
          element={
            <ProtectedRoute>
              <ProfilePage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/audits"
          element={
            <ProtectedRoute>
              <AuditsPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/admin-config/login"
          element={
            <ProtectedRoute>
              <AdminConfigLoginPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/admin-config"
          element={
            <ProtectedRoute>
              <AdminConfigPage />
            </ProtectedRoute>
          }
        />

        <Route path="*" element={<Navigate to="/dashboard" replace />} />
      </Routes>
    </BrowserRouter>
  );
}