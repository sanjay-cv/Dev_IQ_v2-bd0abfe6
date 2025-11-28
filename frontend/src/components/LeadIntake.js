import React, { useEffect, useState } from 'react'
import axios from 'axios'

export default function LeadIntake() {
  const [leads, setLeads] = useState([])
  const [form, setForm] = useState({source: '', accountId: '', contact: {name: '', email: ''}, data: {}, attachments: []})
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  useEffect(() => {
    axios.get(`${process.env.API_URL}/leads`).then(r => setLeads(r.data)).catch(() => {})
  }, [])

  function handleChange(e) {
    const { name, value } = e.target
    if (name.startsWith('contact.')) {
      setForm(f => ({...f, contact: {...f.contact, [name.split('.')[1]]: value}}))
    } else {
      setForm(f => ({...f, [name]: value}))
    }
  }

  function handleSubmit(e) {
    e.preventDefault()
    setError('')
    setSuccess('')
    if (!form.contact.email || !form.accountId || !form.source) {
      setError('All required fields must be filled')
      return
    }
    axios.post(`${process.env.API_URL}/leads`, form)
      .then(r => {
        setSuccess('Lead captured')
        setLeads(ls => [r.data, ...ls])
      })
      .catch(err => setError(err.response?.data?.error || 'Error'))
  }

  return (
    <div>
      <h1>Lead Intake</h1>
      <form onSubmit={handleSubmit} style={{marginBottom: 16}}>
        <label>Source <select name="source" value={form.source} onChange={handleChange} required>
          <option value="">Select</option>
          <option value="webform">Web Form</option>
          <option value="email">Email</option>
          <option value="call">Call</option>
        </select></label>
        <label>Account ID <input name="accountId" value={form.accountId} onChange={handleChange} required /></label>
        <label>Contact Name <input name="contact.name" value={form.contact.name} onChange={handleChange} required /></label>
        <label>Contact Email <input name="contact.email" value={form.contact.email} onChange={handleChange} required /></label>
        <button type="submit">Capture Lead</button>
      </form>
      {error && <div style={{color: 'red'}}>{error}</div>}
      {success && <div style={{color: 'green'}}>{success}</div>}
      <h2>Leads</h2>
      <table border="1">
        <thead><tr><th>ID</th><th>Source</th><th>Account</th><th>Contact</th><th>Status</th></tr></thead>
        <tbody>
          {leads.map(l => (
            <tr key={l.leadId}>
              <td>{l.leadId}</td>
              <td>{l.source}</td>
              <td>{l.accountId}</td>
              <td>{l.contact?.email}</td>
              <td>{l.status}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
