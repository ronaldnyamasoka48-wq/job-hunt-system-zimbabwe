import { useState, useEffect } from 'react'
import { fetchStatus } from '../api'

export default function Dashboard() {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchStatus().then(d => { setData(d); setLoading(false) })
  }, [])

  if (loading) return <p className="empty">Loading...</p>
  if (!data) return <p className="empty">Failed to load</p>

  return (
    <>
      <h2 className="page-title">Dashboard</h2>
      <div className="grid-3">
        <div className="card">
          <h3>Jobs Parsed</h3>
          <div className="stat-value">{data.job_count}</div>
        </div>
        <div className="card">
          <h3>Active Categories</h3>
          <div className="stat-value">{data.active_count}/{data.total_categories}</div>
        </div>
        <div className="card">
          <h3>Target Markets</h3>
          <div style={{ marginTop: 8 }}>
            {data.target_markets.map(m => (
              <span className="tag" key={m}>{m.replace('_', ' ')}</span>
            ))}
          </div>
        </div>
      </div>
      <div className="card">
        <h3>Skills on Record</h3>
        <div style={{ marginTop: 8 }}>
          {data.skills.map(s => <span className="tag" key={s}>{s}</span>)}
        </div>
      </div>
      <div className="card">
        <h3>Categories</h3>
        {Object.entries(data.categories).map(([key, cat]) => (
          <div className="category-row" key={key}>
            <span className="cat-name">{cat.label}</span>
            <span className={cat.active ? 'toggle-on' : 'toggle-off'}>{cat.active ? 'ON' : 'OFF'}</span>
          </div>
        ))}
      </div>
    </>
  )
}
