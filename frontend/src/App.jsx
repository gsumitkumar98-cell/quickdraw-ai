import { useState } from "react";
import Landing from "./pages/Landing";
import DrawRound from "./pages/DrawRound";
import Result from "./pages/Result";

export default function App() {
  const [stage, setStage] = useState("landing");
  const [results, setResults] = useState([]);

  return (
    <>
      {stage === "landing" && <Landing onStart={() => setStage("draw")} />}
      {stage === "draw" && (
        <DrawRound
          onFinish={(res) => {
            setResults(res);
            setStage("results");
          }}
        />
      )}
      {stage === "results" && (
        <Result
          results={results}
          onRestart={() => {
            setResults([]);
            setStage("landing");
          }}
        />
      )}
    </>
  );
}
