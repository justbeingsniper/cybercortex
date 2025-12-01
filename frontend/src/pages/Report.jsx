import { useState, useEffect } from 'react'
import { useParams } from 'react-router-dom'
import { getReport } from '../api/client'

function Report() {
  const { runId } = useParams()
  const [report, setReport] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    const fetchReport = async () => {
      try {
        const data = await getReport(runId)
        setReport(data)
      } catch (err) {
        setError(err.response?.data?.detail || err.message || 'Failed to load report')
      } finally {
        setLoading(false)
      }
    }

    fetchReport()
  }, [runId])

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="text-cyber-blue text-xl">Generating report...</div>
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
      <h1 className="text-3xl font-bold text-cyber-blue">Simulation Report</h1>

      <div className="bg-cyber-dark rounded-lg p-8 border border-cyber-blue/30">
        <div className="prose prose-invert max-w-none">
          <pre className="whitespace-pre-wrap font-sans text-gray-300 leading-relaxed">
            {report.report}
          </pre>
        </div>
      </div>

      <div className="flex space-x-4">
        <button
          onClick={() => {
            const blob = new Blob([report.report], { type: 'text/markdown' })
            const url = URL.createObjectURL(blob)
            const a = document.createElement('a')
            a.href = url
            a.download = `cybercortex_report_${runId.slice(0, 8)}.md`
            a.click()
          }}
          className="bg-cyber-green text-cyber-dark px-6 py-3 rounded-md font-semibold hover:bg-cyber-green/90 transition"
        >
          Download Report
        </button>
      </div>
    </div>
  )
}

export default Report
