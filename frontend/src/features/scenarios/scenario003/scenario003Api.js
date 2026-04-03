import apiClient from "../../../services/apiClient";

export const getScenario003Status = async () => {
  const response = await apiClient.get("/scenarios/003/status/");
  return response.data;
};

export const launchScenario003 = async () => {
  const response = await apiClient.post("/scenarios/003/launch/");
  return response.data;
};

export const validateScenario003 = async () => {
  const response = await apiClient.post("/scenarios/003/validate/");
  return response.data;
};

export const terminateScenario003 = async () => {
  const response = await apiClient.post("/scenarios/003/terminate/");
  return response.data;
};