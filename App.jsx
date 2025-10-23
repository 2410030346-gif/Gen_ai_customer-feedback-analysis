import React, {useState, useEffect} from 'react'
import axios from 'axios'
import UploadForm from './components/UploadForm'
import Dashboard from './components/Dashboard'

export default function App(){
  const [analysis, setAnalysis] = useState(null)
  const [loading, setLoading] = useState(false)

  const fetchLatest = async () =>{
    try{
      const r = await axios.get('/api/latest-analysis')
      setAnalysis(r.data.result_json)
    }catch(e){
      setAnalysis(null)
    }
  }

  useEffect(()=>{fetchLatest()}, [])

  const triggerAnalyze = async () =>{
    setLoading(true)
    await axios.post('/api/analyze', {snapshot_name: 'hackathon-snapshot', top_n: 3})
    await fetchLatest()
    setLoading(false)
  }

  return (
    <div className="min-h-screen p-6 bg-gray-50">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-2xl font-bold mb-4">Customer Feedback Analyser</h1>
        <UploadForm onUploaded={fetchLatest} />
        <div className="mt-4">
          <button onClick={triggerAnalyze} className="px-4 py-2 bg-blue-600 text-white rounded" disabled={loading}>{loading? 'Analyzing...':'Run Analysis'}</button>
        </div>
        <div className="mt-6">
          <Dashboard analysis={analysis} />
        </div>
      </div>
    </div>
  )
}
