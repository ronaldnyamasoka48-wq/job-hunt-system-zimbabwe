import { useState, useEffect } from 'react'
import { fetchJobs, parseJobs } from '../api'

export default function Jobs({ showToast }) {
  const [jobs, setJobs] = useState([])
  const [text, setText] = useState('')
  const [parsing, setParsing] = useState(false)

  const load = () => fetchJobs().then(setJobs)
  useEffect(() => { load() }, [])

  const handleParse = async () => {
    if (!text.trim()) return
    setParsing(true)
    const res = await parseJobs(text)
    if (res.error) {
      showToast(res.error, 'error')
    } else {
      showToast(`Parsed ${res.parsed} job(s)`)
      setText('')
      load()
    }
    setParsing(false)
  }

  return (
    <>
      <h2 className="page-title">Jobs</h2>
      <div className="grid-2">
        <div className="card">
          <h3>Paste Job Listing</h3>
          <div className="form-group">
            <textarea
              placeholder="Paste job text here (from LinkedIn, VacancyMail, etc.)..."
              value={text}
              onChange={e => setText(e.target.value)}
            />
          </div>
          <button onClick={handleParse} disabled={parsing || !text.trim()}>
            {parsing ? 'Parsing...' : 'Parse'}
          </button>
        </div>
        <div className="card">
          <h3>Parsed Jobs ({jobs.length})</h3>
          {jobs.length === 0 ? (
            <p className="empty">No jobs parsed yet.</p>
          ) : (
            [...jobs].reverse().map((j, i) => (
              <div className="job-row" key={i}>
                <div>
                  <div className="company">{j.company || '?'}</div>
                  <div className="role">{j.role || '?'}</div>
                  <div className="meta">
                    {j.location && `${j.location}  |  `}
                    {j.compensation}
                  </div>
                  {j.skills && j.skills.length > 0 && (
                    <div className="meta">Skills: {j.skills.slice(0, 4).join(', ')}</div>
                  )}
                </div>
                <div className="priority">{'*'.repeat(j.priority || 1)}</div>
              </div>
            ))
          )}
        </div>
      </div>
    </>
  )
}
