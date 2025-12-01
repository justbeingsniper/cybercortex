import { Link, useLocation } from 'react-router-dom'

function Layout({ children }) {
  const location = useLocation()

  const isActive = (path) => {
    return location.pathname === path
      ? 'bg-cyber-blue text-cyber-dark'
      : 'text-cyber-blue hover:bg-cyber-blue/10'
  }

  return (
    <div className="min-h-screen bg-cyber-darker">
      <nav className="bg-cyber-dark border-b border-cyber-blue/30">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center">
              <span className="text-2xl font-bold text-cyber-blue">CyberCortex</span>
            </div>
            <div className="flex space-x-4">
              <Link
                to="/"
                className={`px-3 py-2 rounded-md text-sm font-medium transition ${isActive('/')}`}
              >
                Dashboard
              </Link>
              <Link
                to="/simulation"
                className={`px-3 py-2 rounded-md text-sm font-medium transition ${isActive('/simulation')}`}
              >
                Simulation
              </Link>
            </div>
          </div>
        </div>
      </nav>
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {children}
      </main>
    </div>
  )
}

export default Layout
