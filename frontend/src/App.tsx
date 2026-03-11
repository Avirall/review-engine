import { useState } from 'react'
import { submitReview, type ReviewResponse } from './api/review'
import { DebateResult } from './components/DebateResult'
import { ReviewForm } from './components/ReviewForm'
import './index.css'

function App() {
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [result, setResult] = useState<ReviewResponse | null>(null)

  const handleSubmit = async (content: string, subjectOrTopic: string) => {
    setLoading(true)
    setError(null)
    setResult(null)
    try {
      const data = await submitReview({
        content,
        subject_or_topic: subjectOrTopic || undefined,
      })
      setResult(data)
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Request failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div style={{ maxWidth: 720, margin: '0 auto', padding: 24 }}>
      <h1>InsightEngine</h1>
      <p>Peer-Review Agent — Source verification for student notes. Three agent personas debate accuracy and produce a consensus.</p>

      <ReviewForm onSubmit={handleSubmit} disabled={loading} />

      {loading && <p>Reviewing…</p>}
      {error && <p style={{ color: 'crimson' }}>{error}</p>}
      {result && <DebateResult result={result} />}
    </div>
  )
}

export default App
