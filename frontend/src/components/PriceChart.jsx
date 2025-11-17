import React from 'react'
import { Line } from 'react-chartjs-2'
import { Chart as ChartJS, CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend } from 'chart.js'

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend)

export default function PriceChart({chartData}){
  const data = {
    labels: chartData.labels,
    datasets: chartData.datasets.map(ds => ({
      label: ds.label,
      data: ds.data,
      tension: 0.3,
    }))
  }

  return (
    <div>
      <h5>Price Trend</h5>
      <div style={{height:300}}>
        <Line data={data} />
      </div>
    </div>
  )
}
