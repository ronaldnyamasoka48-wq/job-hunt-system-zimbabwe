import { useState } from 'react'
import { generateLeads } from '../api'

export default function Leads({ showToast }) {
  const [industry, setIndustry] = useState('')
  const [leads, setLeads] = useState(null)
  const [loading, setLoading] = useState(false)

  const handleGenerate = async () => {
    if (!industry.trim()) return
    setLoading(true)
    const res = await generateLeads(industry)
    setLeads(res)
    setLoading(false)
    showToast(`Generated ${res.length} lead(s)`)
  }

  return (
    <>
      <h2 className="page-title">Leads</h2>
      <div className="grid-2">
        <div className="card">
          <h3>Generate Leads</h3>
          <div className="form-group">
            <label>Target Industry</label>
            <input
              type="text"
              placeholder="e.g. fintech, ngo, manufacturing, telecom"
              value={industry}
              onChange={e => setIndustry(e.target.value)}
            />
          </div>
          <button onClick={handleGenerate} disabled={loading || !industry.trim()}>
            {loading ? 'Searching...' : 'Generate Leads'}
          </button>
        </div>
        <div className="card">
          <h3>Results</h3>
          {!leads ? (
            <p className="empty">Enter an industry and generate leads.</p>
          ) : leads.length === 0 ? (
            <p className="empty">No leads found.</p>
          ) : (
            leads.map((lead, i) => (
              <div className="lead-card" key={i}>
                <h4>{lead.company}</h4>
                <div className="detail">{lead.sector} &middot; {lead.base}</div>
                <div style={{ marginTop: 8, fontSize: 13, color: '#94a3b8' }}>
                  <strong>Target:</strong>
                  {lead.decision_makers.map((dm, j) => (
                    <span className="tag" key={j}>{dm}</span>
                  ))}
                </div>
                <div className="hook">{lead.value_hook}</div>
              </div>
            ))
          )}
        </div>
      </div>
    </>
  )
}
