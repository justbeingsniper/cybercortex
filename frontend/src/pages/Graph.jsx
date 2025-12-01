import { useState, useEffect } from 'react'
import { useParams } from 'react-router-dom'
import { getGraph } from '../api/client'
import GraphView from '../components/GraphView'

function Graph() {
  const { runId } = useParams()
  const [graphData, setGraphData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    const fetchGraph = async () => {
      try {
        const data = await getGraph(runId)
        setGraphData(data)
      } catch (err) {
        setError(err.response?.data?.detail || err.message || 'Failed to load graph')
      } finally {
        setLoading(false)
      }
    }

    fetchGraph()
  }, [runId])

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="text-cyber-blue text-xl">Loading graph...</div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="bg-cyber-red/20 border border-cyber-red rounded-lg p-6">
        <p className="text-cyber-red font-semibold">Error:</p>
        <p className="text-gray-300">{error}</p>
      </div>
    )
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-3xl font-bold text-cyber-blue">Attack Graph</h1>
        <span className="text-gray-400">Run: {runId.slice(0, 8)}</span>
      </div>

      <div className="bg-cyber-dark rounded-lg p-6 border border-cyber-blue/30">
        <div className="mb-4">
          <h3 className="text-lg font-semibold text-white mb-2">Legend</h3>
          <div className="flex space-x-6">
            <div className="flex items-center space-x-2">
              <div className="w-4 h-4 rounded-full bg-cyber-green"></div>
              <span className="text-gray-300 text-sm">Host</span>
            </div>
            <div className="flex items-center space-x-2">
              <div className="w-4 h-4 rounded-full bg-cyber-red"></div>
              <span className="text-gray-300 text-sm">Event</span>
            </div>
          </div>
        </div>
      </div>

      {graphData && graphData.nodes && graphData.nodes.length > 0 ? (
        <GraphView nodes={graphData.nodes} edges={graphData.edges} />
      ) : (
        <div className="bg-cyber-dark rounded-lg p-6 border border-cyber-blue/30">
          <p className="text-gray-400">No graph data available for this simulation.</p>
        </div>
      )}

      {graphData && (
        <div className="grid grid-cols-2 gap-6">
          <div className="bg-cyber-dark rounded-lg p-6 border border-cyber-blue/30">
            <h3 className="text-lg font-semibold text-cyber-blue mb-2">Nodes</h3>
            <p className="text-3xl font-bold text-white">{graphData.nodes.length}</p>
          </div>
          <div className="bg-cyber-dark rounded-lg p-6 border border-cyber-purple/30">
            <h3 className="text-lg font-semibold text-cyber-purple mb-2">Edges</h3>
            <p className="text-3xl font-bold text-white">{graphData.edges.length}</p>
          </div>
        </div>
      )}
    </div>
  )
}

export default Graph
