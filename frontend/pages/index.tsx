import { useState } from 'react';
import Head from 'next/head';

interface Question {
  question: string;
  choices: string[];
  correct_answer: string;
}

interface Answer {
  question: string;
  selected_answer: string;
}

interface EvaluationResult {
  question: string;
  selected_answer: string;
  correct_answer: string;
  score: number;
  feedback: string;
  context_excerpt: string;
}

const SAMPLE_QUESTIONS: Question[] = [
  {
    question: "What do plants need to make food through photosynthesis?",
    choices: [
      "A: Sunlight, water, and carbon dioxide",
      "B: Only water",
      "C: Only sunlight",
      "D: Soil and rocks"
    ],
    correct_answer: "A"
  },
  {
    question: "What causes earthquakes?",
    choices: [
      "A: Rain and wind",
      "B: Movement of tectonic plates",
      "C: Volcanoes erupting",
      "D: Ocean waves"
    ],
    correct_answer: "B"
  },
  {
    question: "What happens during a solar eclipse?",
    choices: [
      "A: The Earth blocks the Sun",
      "B: The Moon blocks the Sun's light from reaching Earth",
      "C: The Sun disappears",
      "D: Clouds cover the Sun"
    ],
    correct_answer: "B"
  },
  {
    question: "Which planet is known for its beautiful rings?",
    choices: [
      "A: Mars",
      "B: Jupiter",
      "C: Saturn",
      "D: Venus"
    ],
    correct_answer: "C"
  },
  {
    question: "What is a simple machine that helps lift heavy objects?",
    choices: [
      "A: A computer",
      "B: A lever",
      "C: A battery",
      "D: A magnet"
    ],
    correct_answer: "B"
  }
];

export default function QuizPage() {
  const [answers, setAnswers] = useState<Record<number, string>>({});
  const [results, setResults] = useState<EvaluationResult[] | null>(null);
  const [avgScore, setAvgScore] = useState<number | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleAnswerChange = (questionIndex: number, answer: string) => {
    setAnswers(prev => ({ ...prev, [questionIndex]: answer }));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setResults(null);

    if (Object.keys(answers).length !== SAMPLE_QUESTIONS.length) {
      setError('Please answer all questions before submitting!');
      setLoading(false);
      return;
    }

    const userAnswers: Answer[] = SAMPLE_QUESTIONS.map((q, idx) => ({
      question: q.question,
      selected_answer: answers[idx]
    }));

    try {
      const response = await fetch('http://localhost:8000/api/quiz', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          questions: SAMPLE_QUESTIONS,
          answers: userAnswers
        })
      });

      if (!response.ok) {
        throw new Error(`Server error: ${response.statusText}`);
      }

      const data = await response.json();
      setResults(data.results);
      setAvgScore(data.avg_score);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to evaluate quiz');
    } finally {
      setLoading(false);
    }
  };

  const resetQuiz = () => {
    setAnswers({});
    setResults(null);
    setAvgScore(null);
    setError(null);
  };

  return (
    <>
      <Head>
        <title>Grade 3 Science Quiz</title>
      </Head>
      
      <div style={{ maxWidth: '800px', margin: '0 auto', padding: '20px', fontFamily: 'Arial, sans-serif' }}>
        <h1 style={{ textAlign: 'center', color: '#2563eb' }}>Grade 3 Science Quiz</h1>
        <p style={{ textAlign: 'center', color: '#666' }}>Answer 5 questions to test your knowledge!</p>

        {error && (
          <div style={{ background: '#fee2e2', border: '1px solid #ef4444', padding: '12px', borderRadius: '8px', marginBottom: '20px', color: '#991b1b' }}>
            {error}
          </div>
        )}

        {!results ? (
          <form onSubmit={handleSubmit}>
            {SAMPLE_QUESTIONS.map((q, qIdx) => (
              <div key={qIdx} style={{ background: '#f9fafb', padding: '20px', borderRadius: '8px', marginBottom: '20px', border: '1px solid #e5e7eb' }}>
                <h3 style={{ color: '#1f2937', marginBottom: '12px' }}>
                  Question {qIdx + 1}: {q.question}
                </h3>
                
                {q.choices.map((choice) => {
                  const letter = choice.split(':')[0];
                  return (
                    <label key={letter} style={{ display: 'block', padding: '8px', cursor: 'pointer' }}>
                      <input
                        type="radio"
                        name={`question-${qIdx}`}
                        value={letter}
                        checked={answers[qIdx] === letter}
                        onChange={(e) => handleAnswerChange(qIdx, e.target.value)}
                        style={{ marginRight: '8px' }}
                      />
                      {choice}
                    </label>
                  );
                })}
              </div>
            ))}

            <button
              type="submit"
              disabled={loading || Object.keys(answers).length !== SAMPLE_QUESTIONS.length}
              style={{
                width: '100%',
                padding: '12px',
                background: loading ? '#9ca3af' : '#2563eb',
                color: 'white',
                border: 'none',
                borderRadius: '8px',
                fontSize: '16px',
                fontWeight: 'bold',
                cursor: loading ? 'not-allowed' : 'pointer'
              }}
            >
              {loading ? 'Evaluating...' : 'Submit Quiz'}
            </button>
          </form>
        ) : (
          <div>
            <div style={{ background: '#dbeafe', padding: '20px', borderRadius: '8px', marginBottom: '20px', textAlign: 'center' }}>
              <h2 style={{ color: '#1e40af', margin: 0 }}>
                Your Score: {Math.round(avgScore! * 100)}%
              </h2>
            </div>

            {results.map((result, idx) => (
              <div
                key={idx}
                style={{
                  background: result.score === 1 ? '#d1fae5' : '#fee2e2',
                  border: `2px solid ${result.score === 1 ? '#10b981' : '#ef4444'}`,
                  padding: '16px',
                  borderRadius: '8px',
                  marginBottom: '16px'
                }}
              >
                <h4 style={{ marginTop: 0, color: result.score === 1 ? '#065f46' : '#991b1b' }}>
                  Question {idx + 1}: {result.score === 1 ? '✓ Correct' : '✗ Incorrect'}
                </h4>
                <p style={{ margin: '8px 0', color: '#374151' }}>
                  <strong>Your answer:</strong> {result.selected_answer}
                  {result.score !== 1 && ` (Correct: ${result.correct_answer})`}
                </p>
                <p style={{ margin: '8px 0', color: '#374151' }}>
                  <strong>Feedback:</strong> {result.feedback}
                </p>
              </div>
            ))}

            <button
              onClick={resetQuiz}
              style={{
                width: '100%',
                padding: '12px',
                background: '#10b981',
                color: 'white',
                border: 'none',
                borderRadius: '8px',
                fontSize: '16px',
                fontWeight: 'bold',
                cursor: 'pointer'
              }}
            >
              Take Quiz Again
            </button>
          </div>
        )}
      </div>
    </>
  );
}
