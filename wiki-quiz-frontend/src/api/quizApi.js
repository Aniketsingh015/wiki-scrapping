import axios from "axios";

const API = "http://127.0.0.1:8000/api";

export const generateQuiz = async (url) => {
  const response = await axios.post(`${API}/generate`, { url });
  return response.data;
};

export const fetchHistory = async () => {
  const response = await axios.get(`${API}/history`);
  return response.data;
};

export const fetchQuiz = async (articleId) => {
  const response = await axios.get(`${API}/quiz/${articleId}`);
  return response.data;
};