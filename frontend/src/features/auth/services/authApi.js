import apiClient from "../../../services/apiClient";

export const loginWithPassword = async ({ username, password }) => {
  const response = await apiClient.post("/auth/login/", {
    username,
    password,
  });

  return response.data;
};