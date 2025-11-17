import React from 'react'

export default function SummaryCard({text}){
  return (
    <div className="card">
      <div className="card-body">
        <h5 className="card-title">Summary</h5>
        <p className="card-text" style={{whiteSpace:'pre-wrap'}}>{text || 'No summary yet'}</p>
      </div>
    </div>
  )
}
