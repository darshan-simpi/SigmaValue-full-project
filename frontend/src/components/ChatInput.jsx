import React, {useState} from 'react'

export default function ChatInput({onSubmit, loading}){
  const [q, setQ] = useState('')
  const [file, setFile] = useState(null)

  return (
    <div className="d-flex gap-2 align-items-center">
      <input className="form-control" value={q} onChange={e=>setQ(e.target.value)} placeholder="e.g., Analyze Wanawadi or Compare Wakad and Hinjewadi" />
      <input type="file" accept=".xlsx,.xls" onChange={e=>setFile(e.target.files[0])} />
      <button className="btn btn-primary" onClick={()=>onSubmit(q, file)} disabled={loading}>{loading ? 'Working...' : 'Send'}</button>
    </div>
  )
}
