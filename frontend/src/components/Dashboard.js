import React, { useEffect, useState } from 'react'
import axios from 'axios'

export default function Dashboard() {
  const [leads, setLeads] = useState([])
  const [proposals, setProposals] = useState([])
  const [incidents, setIncidents] = useState([])

  useEffect(() => {
    axios.get(`${process.env.API_URL}/leads`).then(r => setLeads(r.data)).catch(() => {})
    axios.get(`${process.env.API_URL}/proposals`).then(r => setProposals(r.data)).catch(() => {})
    axios.get(`${process.env.API_URL}/compliance-incidents`).then(r => setIncidents(r.data)).catch(() => {})
  }, [])

  return (
    <div>
      <h1>SalesIQ Dashboard</h1>
      <section>
        <h2>Pipeline Overview</h2>
        <div>Leads: {leads.length}</div>
        <div>Proposals: {proposals.length}</div>
        <div>Compliance Incidents: {incidents.length}</div>
      </section>
      <section>
        <h2>Active Exceptions</h2>
        {incidents.slice(0, 3).map(i => (
          <div key={i.incidentId} style={{border: '1px solid red', margin: 4, padding: 4}}>
            <b>{i.description}</b> ({i.severity})
          </div>
        ))}
      </section>
    </div>
  )
}
