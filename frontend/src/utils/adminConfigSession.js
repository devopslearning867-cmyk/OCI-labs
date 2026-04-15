export const setAdminConfigToken = (token) => {
  localStorage.setItem("admin_config_token", token);
};

export const getAdminConfigToken = () => {
  return localStorage.getItem("admin_config_token");
};

export const clearAdminConfigToken = () => {
  localStorage.removeItem("admin_config_token");
};