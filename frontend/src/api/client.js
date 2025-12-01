import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export const runSimulation = async () => {
  const response = await apiClient.post('/api/simulations/run')
  return response.data
}

export const getEvents = async (runId) => {
  const response = await apiClient.get(`/api/simulations/${runId}/events`)
  return response.data
}

export const getGraph = async (runId) => {
  const response = await apiClient.get(`/api/graph/${runId}`)
  return response.data
}

export const getReport = async (runId) => {
  const response = await apiClient.get(`/api/reports/${runId}`)
  return response.data
}

export const checkHealth = async () => {
  const response = await apiClient.get('/api/health')
  return response.data
}

export default apiClient
