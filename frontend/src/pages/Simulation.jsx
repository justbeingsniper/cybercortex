import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { runSimulation, getEvents } from '../api/client'

function Simulation() {
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [events, setEvents] = useState([])
  const [error, setError] = useState(null)
  const navigate = useNavigate()

  const handleRunSimulation = async () => {
    setLoading(true)
    setError(null)
    setResult(null)
    setEvents([])

    try {
      const simResult = await runSimulation()
      setResult(simResult)

      const eventsData = await getEvents(simResult.run_id)
      setEvents(eventsData.events || [])
    } catch (err) {
      setError(err.response?.data?.detail || err.message || 'Failed to run simulation')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold text-cyber-blue">Simulation Control</h1>

      <div className="bg-cyber-dark rounded-lg p-6 border border-cyber-blue/30">
        <h2 className="text-xl font-semibold text-white mb-4">Execute Simulation</h2>
        <p className="text-gray-400 mb-6">
          Trigger a new adversarial simulation between Red and Blue RL agents.
        </p>
        <button
          onClick={handleRunSimulation}
          disabled={loading}
          className="bg-cyber-blue text-cyber-dark px-8 py-3 rounded-md font-semibold hover:bg-cyber-blue/90 transition disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {loading ? 'Running...' : 'Run Simulation'}
        </button>
      </div>

      {error && (
        <div className="bg-cyber-red/20 border border-cyber-red rounded-lg p-4">
          <p className="text-cyber-red font-semibold">Error:</p>
          <p className="text-gray-300">{error}</p>
        </div>
      )}

      {result && (
        <div className="bg-cyber-dark rounded-lg p-6 border border-cyber-green/30">
          <h2 className="text-xl font-semibold text-cyber-green mb-4">Simulation Complete</h2>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
            <div>
              <p className="text-gray-400 text-sm">Run ID</p>
              <p className="text-white font-mono text-sm">{result.run_id.slice(0, 8)}</p>
            </div>
            <div>
              <p className="text-gray-400 text-sm">Total Events</p>
              <p className="text-white font-semibold">{result.total_events}</p>
            </div>
            <div>
              <p className="text-gray-400 text-sm">Red Actions</p>
              <p className="text-cyber-red font-semibold">{result.red_actions}</p>
            </div>
            <div>
              <p className="text-gray-400 text-sm">Blue Actions</p>
              <p className="text-cyber-blue font-semibold">{result.blue_actions}</p>
            </div>
          </div>
          <div className="flex space-x-4">
            <button
              onClick={() => navigate(`/graph/${result.run_id}`)}
              className="bg-cyber-purple text-white px-6 py-2 rounded-md hover:bg-cyber-purple/80 transition"
            >
              View Graph
            </button>
            <button
              onClick={() => navigate(`/report/${result.run_id}`)}
              className="bg-cyber-green text-cyber-dark px-6 py-2 rounded-md hover:bg-cyber-green/80 transition"
            >
              View Report
            </button>
          </div>
        </div>
      )}

      {events.length > 0 && (
        <div className="bg-cyber-dark rounded-lg p-6 border border-cyber-blue/30">
          <h2 className="text-xl font-semibold text-white mb-4">Event Timeline</h2>
          <div className="space-y-2 max-h-96 overflow-y-auto">
            {events.slice(0, 50).map((event, idx) => (
              <div
                key={idx}
                className={`p-3 rounded ${
                  event.event_type === 'red'
                    ? 'bg-cyber-red/10 border border-cyber-red/30'
                    : 'bg-cyber-blue/10 border border-cyber-blue/30'
                }`}
              >
                <div className="flex items-center justify-between">
                  <span className={`font-semibold ${event.event_type === 'red' ? 'text-cyber-red' : 'text-cyber-blue'}`}>
                    {event.actor}
                  </span>
                  <span className="text-gray-400 text-sm">{event.action}</span>
                </div>
                {event.target && (
                  <p className="text-gray-300 text-sm mt-1">Target: {event.target}</p>
                )}
                {event.mitre_id && (
                  <p className="text-cyber-purple text-xs mt-1">MITRE: {event.mitre_id}</p>
                )}
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}

export default Simulation
