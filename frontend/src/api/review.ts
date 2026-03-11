const getBaseUrl = () => import.meta.env.VITE_API_URL || '';

export interface PersonaResult {
  name: string;
  verdict: string;
  reasoning: string;
  confidence?: string;
  suggested_corrections?: string[];
}

export interface ReviewResponse {
  personas: PersonaResult[];
  consensus_verdict: string;
  consensus_explanation: string;
  score?: number;
}

export interface ReviewRequest {
  content: string;
  subject_or_topic?: string | null;
}

export async function submitReview(req: ReviewRequest): Promise<ReviewResponse> {
  const base = getBaseUrl();
  const url = base ? `${base.replace(/\/$/, '')}/api/review` : '/api/review';
  const res = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      content: req.content,
      subject_or_topic: req.subject_or_topic || undefined,
    }),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error((err as { detail?: string }).detail || `Request failed: ${res.status}`);
  }
  return res.json() as Promise<ReviewResponse>;
}
