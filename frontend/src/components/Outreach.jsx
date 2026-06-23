import { useState } from 'react'
import { generateOutreach } from '../api'

export default function Outreach({ showToast }) {
  const [company, setCompany] = useState('')
  const [role, setRole] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)

  const handleGenerate = async () => {
    if (!company.trim() || !role.trim()) return
    setLoading(true)
    const res = await generateOutreach(company, role)
    setResult(res)
    setLoading(false)
    showToast('Outreach generated')
  }

  const copy = (text) => {
    navigator.clipboard.writeText(text)
    showToast('Copied to clipboard')
  }

  return (
    <>
      <h2 className="page-title">Outreach</h2>
      <div className="grid-2">
        <div className="card">
          <h3>Generate Outreach Copy</h3>
          <div className="form-group">
            <label>Company Name</label>
            <input type="text" placeholder="e.g. Econet Wireless" value={company} onChange={e => setCompany(e.target.value)} />
          </div>
          <div className="form-group">
            <label>Role / Position</label>
            <input type="text" placeholder="e.g. Junior IoT Engineer" value={role} onChange={e => setRole(e.target.value)} />
          </div>
          <button onClick={handleGenerate} disabled={loading || !company.trim() || !role.trim()}>
            {loading ? 'Generating...' : 'Generate'}
          </button>
        </div>
        <div className="card">
          <h3>Result</h3>
          {!result ? (
            <p className="empty">Enter company and role, then generate.</p>
          ) : (
            <>
              <div style={{ marginBottom: 8, color: '#38bdf8', fontWeight: 600 }}>
                {result.company} - {result.role}
                <span className="tag" style={{ marginLeft: 8 }}>{result.category}</span>
              </div>
              <div style={{ marginBottom: 16 }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 6 }}>
                  <strong style={{ fontSize: 14 }}>Formal Email</strong>
                  <button className="small secondary" onClick={() => copy(result.formal_email)}>Copy</button>
                </div>
                <div className="outreach-email">{result.formal_email}</div>
              </div>
              <div>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 6 }}>
                  <strong style={{ fontSize: 14 }}>LinkedIn / InMail</strong>
                  <button className="small secondary" onClick={() => copy(result.linkedin_pitch)}>Copy</button>
                </div>
                <div className="outreach-li">{result.linkedin_pitch}</div>
              </div>
            </>
          )}
        </div>
      </div>
    </>
  )
}
