import apiClient from "../../../services/apiClient";
import { getAdminConfigToken } from "../../../utils/adminConfigSession";

const adminHeaders = () => ({
  headers: {
    "X-Admin-Config-Token": getAdminConfigToken() || "",
  },
});

export const loginAdminConfig = async (username, password) => {
  const response = await apiClient.post("/admin-config/login/", {
    username,
    password,
  });
  return response.data;
};

export const getAdminConfigSettings = async () => {
  const response = await apiClient.get("/admin-config/settings/", adminHeaders());
  return response.data;
};

export const saveAdminConfigSettings = async (payload) => {
  const response = await apiClient.post("/admin-config/settings/", payload, adminHeaders());
  return response.data;
};