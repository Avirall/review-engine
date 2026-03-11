import type { ReviewResponse } from '../api/review';

interface DebateResultProps {
  result: ReviewResponse;
}

export function DebateResult({ result }: DebateResultProps) {
  const { personas, consensus_verdict, consensus_explanation, score } = result;

  return (
    <section style={{ marginTop: 24 }}>
      <h2 style={{ marginBottom: 12 }}>Consensus</h2>
      <p>
        <strong>Verdict:</strong> {consensus_verdict}
        {score != null && (
          <span style={{ marginLeft: 8 }}>(Score: {Math.round(score)}/100)</span>
        )}
      </p>
      <p>{consensus_explanation}</p>

      <h3 style={{ marginTop: 24, marginBottom: 12 }}>Agent assessments</h3>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
        {personas.map((p) => (
          <div
            key={p.name}
            style={{
              border: '1px solid #ccc',
              borderRadius: 8,
              padding: 16,
              background: '#fafafa',
            }}
          >
            <h4 style={{ margin: '0 0 8px 0' }}>{p.name}</h4>
            <p style={{ margin: '0 0 8px 0', fontWeight: 600 }}>Verdict: {p.verdict}</p>
            <div style={{ whiteSpace: 'pre-wrap', fontSize: 14 }}>{p.reasoning}</div>
            {p.suggested_corrections && p.suggested_corrections.length > 0 && (
              <ul style={{ marginTop: 8, marginBottom: 0 }}>
                {p.suggested_corrections.map((c, i) => (
                  <li key={i}>{c}</li>
                ))}
              </ul>
            )}
          </div>
        ))}
      </div>
    </section>
  );
}
