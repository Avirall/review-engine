import { useState } from 'react';

interface ReviewFormProps {
  onSubmit: (content: string, subjectOrTopic: string) => void;
  disabled?: boolean;
}

export function ReviewForm({ onSubmit, disabled }: ReviewFormProps) {
  const [content, setContent] = useState('');
  const [subjectOrTopic, setSubjectOrTopic] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (content.trim()) {
      onSubmit(content.trim(), subjectOrTopic.trim());
    }
  };

  return (
    <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '1rem', maxWidth: 560 }}>
      <label>
        <span style={{ display: 'block', marginBottom: 4, fontWeight: 600 }}>Notes to review</span>
        <textarea
          value={content}
          onChange={(e) => setContent(e.target.value)}
          placeholder="Paste or type student notes here..."
          rows={8}
          required
          disabled={disabled}
          style={{ width: '100%', padding: 8, boxSizing: 'border-box' }}
        />
      </label>
      <label>
        <span style={{ display: 'block', marginBottom: 4, fontWeight: 600 }}>Subject / topic (optional)</span>
        <input
          type="text"
          value={subjectOrTopic}
          onChange={(e) => setSubjectOrTopic(e.target.value)}
          placeholder="e.g. Biology, Calculus"
          disabled={disabled}
          style={{ width: '100%', padding: 8, boxSizing: 'border-box' }}
        />
      </label>
      <button type="submit" disabled={disabled || !content.trim()} style={{ padding: '10px 16px', cursor: disabled ? 'not-allowed' : 'pointer' }}>
        Submit for review
      </button>
    </form>
  );
}
