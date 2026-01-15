import "../styles/result.css";

export default function Result({ results, onRestart }) {
  return (
    <div className="result-page">
      <h1>Well drawn!</h1>

      <div className="cards">
        {results.map((r, i) => (
          <div key={i} className="card">
            <p><b>Prompt:</b> {r.word}</p>
            <p><b>AI Guess:</b> {r.guess || "—"}</p>
            <p><b>Confidence:</b> {Math.round(r.confidence * 100)}%</p>
          </div>
        ))}
      </div>

      <button onClick={onRestart}>Play Again</button>
    </div>
  );
}
