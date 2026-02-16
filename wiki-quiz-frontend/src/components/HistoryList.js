import React, { useEffect, useState } from "react";
import { fetchHistory } from "../api/quizApi";

export default function HistoryList({ onSelect }) {
  const [history, setHistory] = useState([]);  // must default to []

  useEffect(() => {
    loadHistory();
  }, []);

  const loadHistory = async () => {
    try {
      const data = await fetchHistory();

      // Ensure always array
      if (Array.isArray(data)) {
        setHistory(data);
      } else {
        console.error("Invalid history format:", data);
        setHistory([]);
      }
    } catch (err) {
      console.error("Failed to load history:", err);
      setHistory([]);
    }
  };

  // 🛡 Prevent crash while loading
  if (!history) return <p>Loading...</p>;

  if (history.length === 0) {
    return <p>No quizzes generated yet.</p>;
  }

  return (
    <div>
      {history.map((item) => (
        <div key={item.id} style={{ marginBottom: "10px" }}>
          <strong>{item.title}</strong>
          <button
            style={{ marginLeft: "10px" }}
            onClick={() => onSelect(item.id)}
          >
            View Quiz
          </button>
        </div>
      ))}
    </div>
  );
}