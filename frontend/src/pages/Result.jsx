import "../styles/result.css";

export default function Result({ results, onRestart }) {
  return (
    <div className="results-page">
      <h1>Well drawn!</h1>
      <p>Our AI recognized some of your doodles.</p>

      <div className="grid">
        {results.map((r, i) => (
          <div key={i} className="card">
            <div className={`icon ${r.correct ? "ok" : "bad"}`}>
              {r.correct ? "✓" : "✖"}
            </div>
            <p className="label">{r.target}</p>
          </div>
        ))}
      </div>

      <button onClick={onRestart}>Play Again</button>
    </div>
  );
}
