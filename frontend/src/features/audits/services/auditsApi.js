import apiClient from "../../../services/apiClient";

export const getAuditOverview = async () => {
  const response = await apiClient.get("/audits/overview/");
  return response.data;
};