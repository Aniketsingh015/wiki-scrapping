import { useState } from "react";

export default function GenerateQuiz({ onGenerate }) {
  const [url, setUrl] = useState("");

  const submit = () => {
    if (!url) return alert("Enter Wikipedia URL");
    onGenerate(url);
    setUrl("");
  };

  return (
    <div style={{ marginBottom: "20px" }}>
      <h2>Generate Quiz</h2>
      <input
        type="text"
        placeholder="Paste Wikipedia URL..."
        value={url}
        onChange={(e) => setUrl(e.target.value)}
        style={{ width: "400px" }}
      />
      <button onClick={submit}>Generate</button>
    </div>
  );
}