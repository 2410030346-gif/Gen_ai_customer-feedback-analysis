import React from 'react'
import InsightsCard from './InsightsCard'

export default function Dashboard({analysis}){
  if(!analysis) return <div className="p-4 bg-white rounded shadow">No analysis available yet.</div>
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
      <InsightsCard title="Top Likes" items={analysis.top_likes || []} />
      <InsightsCard title="Top Improvements" items={analysis.top_improvements || []} />
      <InsightsCard title="Sentiment Summary" items={[{text: `Positive: ${analysis.sentiment_summary?.positive || 0}`},{text: `Neutral: ${analysis.sentiment_summary?.neutral || 0}`},{text: `Negative: ${analysis.sentiment_summary?.negative || 0}` }]} />
      <InsightsCard title="Examples" items={(analysis.examples?.positive || []).concat(analysis.examples?.negative || [])} />
    </div>
  )
}
