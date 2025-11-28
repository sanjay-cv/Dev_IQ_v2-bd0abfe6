import React, { useState } from 'react'
import axios from 'axios'

export default function Settings() {
  const [kill, setKill] = useState(false)
  const [msg, setMsg] = useState('')

  function handleKillSwitch() {
    if (!window.confirm('Are you sure you want to kill all agents?')) return
    axios.post(`${process.env.API_URL}/settings/kill-switch`)
      .then(r => {
        setKill(true)
        setMsg('All agent modules disabled')
      })
      .catch(err => setMsg(err.response?.data?.error || 'Error'))
  }

  return (
    <div>
      <h1>Settings</h1>
      <button onClick={handleKillSwitch} disabled={kill} style={{background: 'red', color: 'white'}}>
        Kill Switch: Disable All Agents
      </button>
      {msg && <div>{msg}</div>}
    </div>
  )
}
