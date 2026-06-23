const API = '/api'

export async function fetchStatus() {
  const res = await fetch(`${API}/status`)
  return res.json()
}

export async function fetchJobs() {
  const res = await fetch(`${API}/jobs`)
  return res.json()
}

export async function parseJobs(text) {
  const res = await fetch(`${API}/parse`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ text }),
  })
  return res.json()
}

export async function generateLeads(industry) {
  const res = await fetch(`${API}/leads`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ industry }),
  })
  return res.json()
}

export async function generateOutreach(company, role) {
  const res = await fetch(`${API}/outreach`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ company, role }),
  })
  return res.json()
}

export async function toggleFilter(category, action) {
  const res = await fetch(`${API}/filter`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ category, action }),
  })
  return res.json()
}
