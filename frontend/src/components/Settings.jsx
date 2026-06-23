import { useState, useEffect } from 'react'
import { fetchStatus, toggleFilter } from '../api'

export default function Settings({ showToast }) {
  const [categories, setCategories] = useState({})
  const [loading, setLoading] = useState(true)

  const load = () => {
    setLoading(true)
    fetchStatus().then(d => { setCategories(d.categories); setLoading(false) })
  }
  useEffect(() => { load() }, [])

  const handleToggle = async (key, currentActive) => {
    const action = currentActive ? 'off' : 'on'
    const res = await toggleFilter(key, action)
    if (res.error) {
      showToast(res.error, 'error')
    } else {
      showToast(`${res.active ? 'Enabled' : 'Disabled'} category`)
      load()
    }
  }

  if (loading) return <p className="empty">Loading...</p>

  return (
    <>
      <h2 className="page-title">Settings</h2>
      <div className="card" style={{ maxWidth: 600 }}>
        <h3>Category Filters</h3>
        <p style={{ fontSize: 13, color: '#64748b', marginBottom: 12 }}>
          Toggle categories on/off. Disabled categories are excluded from parsing and lead generation.
        </p>
        {Object.entries(categories).map(([key, cat]) => (
          <div className="category-row" key={key}>
            <div>
              <div className="cat-name">{cat.label}</div>
              <div style={{ fontSize: 12, color: '#64748b', marginTop: 2 }}>{cat.roles.slice(0, 3).join(', ')}</div>
            </div>
            <button
              className={`small ${cat.active ? 'danger' : ''}`}
              onClick={() => handleToggle(key, cat.active)}
            >
              {cat.active ? 'Turn OFF' : 'Turn ON'}
            </button>
          </div>
        ))}
      </div>
    </>
  )
}
