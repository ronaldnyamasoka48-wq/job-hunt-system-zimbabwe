import { useState } from 'react'
import Dashboard from './components/Dashboard'
import Jobs from './components/Jobs'
import Leads from './components/Leads'
import Outreach from './components/Outreach'
import Settings from './components/Settings'

const pages = [
  { key: 'dashboard', label: 'Dashboard' },
  { key: 'jobs', label: 'Jobs' },
  { key: 'leads', label: 'Leads' },
  { key: 'outreach', label: 'Outreach' },
  { key: 'settings', label: 'Settings' },
]

export default function App() {
  const [page, setPage] = useState('dashboard')
  const [toast, setToast] = useState(null)

  const showToast = (msg, type) => {
    setToast({ msg, type })
    setTimeout(() => setToast(null), 3000)
  }

  const pageComponent = {
    dashboard: <Dashboard />,
    jobs: <Jobs showToast={showToast} />,
    leads: <Leads showToast={showToast} />,
    outreach: <Outreach showToast={showToast} />,
    settings: <Settings showToast={showToast} />,
  }

  return (
    <>
      <nav className="navbar">
        <h1>Job Hunt System</h1>
        {pages.map(p => (
          <a key={p.key} href="#" className={page === p.key ? 'active' : ''} onClick={e => { e.preventDefault(); setPage(p.key) }}>
            {p.label}
          </a>
        ))}
      </nav>
      <div className="container">
        {pageComponent[page] || <Dashboard />}
      </div>
      {toast && <div className={`toast ${toast.type || ''}`}>{toast.msg}</div>}
    </>
  )
}
