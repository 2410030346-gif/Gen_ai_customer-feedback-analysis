import React from 'react'

export default function InsightsCard({title, items}){
  return (
    <div className="p-4 bg-white rounded shadow">
      <h3 className="font-semibold mb-2">{title}</h3>
      <ul className="list-disc pl-5">
        {items && items.length ? items.map((it, i)=> (
          <li key={i} className="mb-1">{typeof it === 'string' ? it : (it.text || JSON.stringify(it))}{it.count? ` — ${it.count}` : ''}</li>
        )) : <li className="text-sm text-gray-500">No items</li>}
      </ul>
    </div>
  )
}
