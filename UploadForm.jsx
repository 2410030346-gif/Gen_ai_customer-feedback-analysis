import React, {useState} from 'react'
import axios from 'axios'

export default function UploadForm({onUploaded}){
  const [file, setFile] = useState(null)
  const [message, setMessage] = useState('')

  const submit = async (e) =>{
    e.preventDefault()
    if(!file) return
    const fd = new FormData()
    fd.append('file', file)
    const r = await axios.post('/api/upload-csv', fd, {headers: {'Content-Type': 'multipart/form-data'}})
    setMessage(`Created ${r.data.created} feedback rows`)
    if(onUploaded) onUploaded()
  }

  return (
    <form onSubmit={submit} className="p-4 bg-white rounded shadow">
      <label className="block text-sm font-medium text-gray-700">Upload feedback CSV (column `text`)</label>
      <input type="file" accept=".csv" onChange={e=>setFile(e.target.files[0])} className="mt-2" />
      <div className="mt-3">
        <button className="px-3 py-1 bg-green-600 text-white rounded">Upload</button>
      </div>
      <p className="mt-2 text-sm text-gray-600">{message}</p>
    </form>
  )
}
