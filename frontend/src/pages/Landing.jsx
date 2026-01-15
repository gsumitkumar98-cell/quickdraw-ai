import "../styles/landing.css";

export default function Landing({ onStart }) {
  return (
    <div className="landing">
      <h1>Quick, Draw!</h1>
      <p>Can AI recognize your doodles?</p>
      <button onClick={onStart}>Let’s Draw!</button>
    </div>
  );
}
