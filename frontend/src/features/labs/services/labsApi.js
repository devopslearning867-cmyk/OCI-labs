import apiClient from "../../../services/apiClient";

export const getLabs = async () => {
  const response = await apiClient.get("/labs/");
  return response.data;
};

export const getLabStatus = async (slug) => {
  const response = await apiClient.get(`/labs/${slug}/status/`);
  return response.data;
};

export const startLab = async (slug) => {
  const response = await apiClient.post(`/labs/${slug}/start/`);
  return response.data;
};

export const submitLab = async (slug) => {
  const response = await apiClient.post(`/labs/${slug}/submit/`);
  return response.data;
};

export const terminateLab = async (slug) => {
  const response = await apiClient.post(`/labs/${slug}/terminate/`);
  return response.data;
};