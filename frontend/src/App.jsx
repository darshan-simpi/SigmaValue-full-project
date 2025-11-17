import React, {useState} from 'react'
import ChatInput from './components/ChatInput'
import SummaryCard from './components/SummaryCard'
import PriceChart from './components/PriceChart'
import DataTable from './components/DataTable'
import axios from 'axios'

export default function App(){
  const [summary, setSummary] = useState('')
  const [chart, setChart] = useState(null)
  const [table, setTable] = useState([])
  const [loading, setLoading] = useState(false)

  async function handleQuery(query, file){
    try{
      setLoading(true)
      const form = new FormData()
      form.append('query', query)
      if(file) form.append('file', file)

      const res = await axios.post('http://127.0.0.1:8000/api/analyze/', form, { headers: { 'Content-Type': 'multipart/form-data' } })
      setSummary(res.data.summary)
      setChart(res.data.chart)
      setTable(res.data.table)
    }catch(err){
      console.error(err)
      alert('Error: ' + (err.response?.data?.error || err.message))
    }finally{ setLoading(false) }
  }

  return (
    <div className="container py-4">
      <h2>Mini Real Estate Analysis Chatbot</h2>
      <ChatInput onSubmit={handleQuery} loading={loading} />

      <div className="mt-3">
        <SummaryCard text={summary} />
      </div>

      <div className="row mt-3">
        <div className="col-md-6">{chart && <PriceChart chartData={chart} />}</div>
        <div className="col-md-6"><DataTable rows={table} /></div>
      </div>
    </div>
  )
}
