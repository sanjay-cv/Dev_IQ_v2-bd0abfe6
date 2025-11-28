import React, { useEffect, useState } from 'react'
import axios from 'axios'

export default function ProposalList() {
  const [proposals, setProposals] = useState([])
  useEffect(() => {
    axios.get(`${process.env.API_URL}/proposals`).then(r => setProposals(r.data)).catch(() => {})
  }, [])

  return (
    <div>
      <h1>Proposals</h1>
      <table border="1">
        <thead><tr><th>ID</th><th>Status</th><th>Opportunity</th><th>Products</th><th>Compliance</th></tr></thead>
        <tbody>
          {proposals.map(p => (
            <tr key={p.proposalId}>
              <td>{p.proposalId}</td>
              <td>{p.status}</td>
              <td>{p.opportunityId}</td>
              <td>{p.products?.map(pr => pr.productId).join(', ')}</td>
              <td>{p.complianceStatus}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
