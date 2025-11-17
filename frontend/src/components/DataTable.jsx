import React from 'react'

export default function DataTable({rows}){
  if(!rows || rows.length === 0) return <div>No rows</div>
  const cols = Object.keys(rows[0]).slice(0, 10)
  return (
    <div style={{maxHeight:400, overflow:'auto'}}>
      <table className="table table-sm">
        <thead>
          <tr>{cols.map(c => <th key={c}>{c}</th>)}</tr>
        </thead>
        <tbody>
          {rows.map((r,i) => (
            <tr key={i}>{cols.map(c => <td key={c}>{String(r[c])}</td>)}</tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
