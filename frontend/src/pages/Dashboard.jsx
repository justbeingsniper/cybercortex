import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { checkHealth } from '../api/client'

function Dashboard() {
  const [status, setStatus] = useState('checking')
  const [recentRuns] = useState([])

  useEffect(() => {
    checkHealth()
      .then(() => setStatus('online'))
      .catch(() => setStatus('offline'))
  }, [])

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-3xl font-bold text-cyber-blue">Dashboard</h1>
        <div className="flex items-center space-x-2">
          <div className={`w-3 h-3 rounded-full ${status === 'online' ? 'bg-cyber-green' : 'bg-cyber-red'}`}></div>
          <span className="text-sm text-gray-400">API {status}</span>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-cyber-dark rounded-lg p-6 border border-cyber-blue/30">
          <h3 className="text-lg font-semibold text-cyber-green mb-2">Total Simulations</h3>
          <p className="text-4xl font-bold text-white">{recentRuns.length}</p>
        </div>

        <div className="bg-cyber-dark rounded-lg p-6 border border-cyber-purple/30">
          <h3 className="text-lg font-semibold text-cyber-purple mb-2">Red Actions</h3>
          <p className="text-4xl font-bold text-white">0</p>
        </div>

        <div className="bg-cyber-dark rounded-lg p-6 border border-cyber-blue/30">
          <h3 className="text-lg font-semibold text-cyber-blue mb-2">Blue Actions</h3>
          <p className="text-4xl font-bold text-white">0</p>
        </div>
      </div>

      <div className="bg-cyber-dark rounded-lg p-6 border border-cyber-blue/30">
        <h2 className="text-xl font-bold text-cyber-blue mb-4">Quick Start</h2>
        <p className="text-gray-300 mb-4">
          Run your first adversarial cyber simulation to see CyberCortex in action.
        </p>
        <Link
          to="/simulation"
          className="inline-block bg-cyber-blue text-cyber-dark px-6 py-3 rounded-md font-semibold hover:bg-cyber-blue/90 transition"
        >
          Start Simulation
        </Link>
      </div>

      {recentRuns.length > 0 && (
        <div className="bg-cyber-dark rounded-lg p-6 border border-cyber-blue/30">
          <h2 className="text-xl font-bold text-cyber-blue mb-4">Recent Simulations</h2>
          <div className="space-y-2">
            {recentRuns.map((run) => (
              <div key={run.run_id} className="flex items-center justify-between p-3 bg-cyber-darker rounded">
                <span className="text-gray-300">{run.run_id.slice(0, 8)}</span>
                <div className="flex space-x-2">
                  <Link
                    to={`/graph/${run.run_id}`}
                    className="text-cyber-blue hover:text-cyber-blue/80 text-sm"
                  >
                    View Graph
                  </Link>
                  <Link
                    to={`/report/${run.run_id}`}
                    className="text-cyber-green hover:text-cyber-green/80 text-sm"
                  >
                    View Report
                  </Link>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}

export default Dashboard
