import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import Layout from './components/Layout'
import Dashboard from './pages/Dashboard'
import Simulation from './pages/Simulation'
import Graph from './pages/Graph'
import Report from './pages/Report'

function App() {
  return (
    <Router>
      <Layout>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/simulation" element={<Simulation />} />
          <Route path="/graph/:runId" element={<Graph />} />
          <Route path="/report/:runId" element={<Report />} />
        </Routes>
      </Layout>
    </Router>
  )
}

export default App
