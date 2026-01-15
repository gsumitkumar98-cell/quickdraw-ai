import { useRef, useEffect, useState } from "react";

export default function Canvas({ exportRef, round }) {
  const canvasRef = useRef(null);
  const ctxRef = useRef(null);
  const [drawing, setDrawing] = useState(false);

  useEffect(() => {
    const canvas = canvasRef.current;
    canvas.width = 800;
    canvas.height = 400;

    const ctx = canvas.getContext("2d");
    ctx.lineCap = "round";
    ctx.lineWidth = 9;
    ctx.strokeStyle = "#000";

    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctxRef.current = ctx;

    exportRef.current = () =>
      canvas.toDataURL("image/png");
  }, [round]);

  const start = (e) => {
    setDrawing(true);
    ctxRef.current.beginPath();
    ctxRef.current.moveTo(e.nativeEvent.offsetX, e.nativeEvent.offsetY);
  };

  const draw = (e) => {
    if (!drawing) return;
    ctxRef.current.lineTo(e.nativeEvent.offsetX, e.nativeEvent.offsetY);
    ctxRef.current.stroke();
  };

  const stop = () => setDrawing(false);

  return (
    <canvas
      ref={canvasRef}
      onMouseDown={start}
      onMouseMove={draw}
      onMouseUp={stop}
      onMouseLeave={stop}
    />
  );
}
