import { useEffect, useRef, useState } from "react";
import Canvas from "../components/Canvas";
import { sendDrawingForGuess } from "../services/api";
import { DRAW_WORDS } from "../data/prompts";
import "../styles/draw.css";

const ROUND_TIME = 10;
const TOTAL_ROUNDS = 3;

// helper → shuffle & pick N
function getRandomWords(words, count) {
  return [...words]
    .sort(() => Math.random() - 0.5)
    .slice(0, count);
}

export default function DrawRound({ onFinish }) {
  // 🔥 pick random words ONCE
  const wordsRef = useRef(getRandomWords(DRAW_WORDS, TOTAL_ROUNDS));

  const WORDS = wordsRef.current;

  const [round, setRound] = useState(0);
  const [time, setTime] = useState(ROUND_TIME);

  const resultsRef = useRef([]);
  const exportRef = useRef(null);
  const submittedRef = useRef(false);

  // Reset timer every round
  useEffect(() => {
    submittedRef.current = false;
    setTime(ROUND_TIME);

    const interval = setInterval(() => {
      setTime((t) => t - 1);
    }, 1000);

    return () => clearInterval(interval);
  }, [round]);

  // Auto submit when timer ends
  useEffect(() => {
    if (time > 0 || submittedRef.current) return;
    submittedRef.current = true;
    submit();
  }, [time]);

  const submit = async () => {
    const image = exportRef.current();
    const res = await sendDrawingForGuess(image, WORDS[round]);


    resultsRef.current.push({
      target: WORDS[round],
      guess: res.guess || "",
      correct: res.correct,
      confidence: res.confidence ?? 0,
    });

    setTimeout(() => {
      if (round < WORDS.length - 1) {
        setRound((r) => r + 1);
      } else {
        onFinish(resultsRef.current);
      }
    }, 500);
  };

  return (
    <div className="draw-page">
      <p className="progress">
        Drawing {round + 1} / {WORDS.length}
      </p>

      <h1 className="prompt">
        Draw <span>{WORDS[round]}</span>
      </h1>

      <p className="timer">{time}s</p>

      <Canvas exportRef={exportRef} round={round} />
    </div>
  );
}
