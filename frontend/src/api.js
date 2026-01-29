import axios from 'axios';
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 30000,
});
export const predictSequence = async (sequence) => {
  try {
    const response = await api.post('/predict', { sequence });
    return { success: true, data: response.data };
  } catch (error) {
    const message = error.response?.data?.detail || error.message || 'Prediction failed';
    return { success: false, error: message };
  }
};
export const getHistory = async (limit = 10) => {
  try {
    const response = await api.get(`/history?limit=${limit}`);
    return { success: true, data: response.data };
  } catch (error) {
    return { success: false, error: error.message };
  }
};
export const getStats = async () => {
  try {
    const response = await api.get('/stats');
    return { success: true, data: response.data };
  } catch (error) {
    return { success: false, error: error.message };
  }
};
export const healthCheck = async () => {
  try {
    const response = await api.get('/');
    return { success: true, data: response.data };
  } catch (error) {
    return { success: false, error: error.message };
  }
};
export default api;