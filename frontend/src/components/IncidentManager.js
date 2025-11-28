import React, { useEffect, useState } from 'react'
import axios from 'axios'

export default function IncidentManager() {
  const [incidents, setIncidents] = useState([])
  useEffect(() => {
    axios.get(`${process.env.API_URL}/compliance-incidents`).then(r => setIncidents(r.data)).catch(() => {})
  }, [])

  return (
    <div>
      <h1>Compliance Incidents</h1>
      <table border="1">
        <thead><tr><th>ID</th><th>Description</th><th>Severity</th><th>Status</th><th>Proposal</th></tr></thead>
        <tbody>
          {incidents.map(i => (
            <tr key={i.incidentId}>
              <td>{i.incidentId}</td>
              <td>{i.description}</td>
              <td>{i.severity}</td>
              <td>{i.status}</td>
              <td>{i.proposalId}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
