import apiClient from "../../../services/apiClient";

export const createServiceUser = async () => {
  const response = await apiClient.post("/scenarios/004/create/");
  return response.data;
};