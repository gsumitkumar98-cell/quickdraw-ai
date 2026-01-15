import { useEffect, useRef, useState } from "react";

export default function Timer({ seconds, onEnd }) {
  const [time, setTime] = useState(seconds);
  const firedRef = useRef(false); // 🔒 prevents double fire

  useEffect(() => {
    if (time === 0 && !firedRef.current) {
      firedRef.current = true;
      onEnd();
      return;
    }

    const id = setTimeout(() => {
      setTime((t) => t - 1);
    }, 1000);

    return () => clearTimeout(id);
  }, [time]);

  return <div className="timer">⏱ {time}s</div>;
}
