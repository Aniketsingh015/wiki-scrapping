import React, { useEffect, useState } from "react";
import { fetchQuiz } from "../api/quizApi";

export default function QuizModal({ articleId, onClose }) {
  const [quiz, setQuiz] = useState([]);
  const [answers, setAnswers] = useState({});

  useEffect(() => {
    loadQuiz();
  }, [articleId]);

  const loadQuiz = async () => {
    try {
      const data = await fetchQuiz(articleId);

      console.log("Quiz API Response:", data); // ← DEBUG

      // Backend already returns array → use directly
      if (Array.isArray(data)) {
        setQuiz(data);
      } else {
        setQuiz([]);
      }
    } catch (err) {
      console.error("Failed loading quiz", err);
      setQuiz([]);
    }
  };

  const handleAnswer = (qIndex, optIndex) => {
    if (answers[qIndex] !== undefined) return;

    setAnswers(prev => ({
      ...prev,
      [qIndex]: optIndex
    }));
  };

  const getOptionStyle = (qIndex, opt, optIndex) => {
    if (answers[qIndex] === undefined) return {};

    if (opt.is_correct) {
      return { backgroundColor: "#d4edda", border: "1px solid green" };
    }

    if (answers[qIndex] === optIndex && !opt.is_correct) {
      return { backgroundColor: "#f8d7da", border: "1px solid red" };
    }

    return { opacity: 0.6 };
  };

  if (!quiz.length) {
    return (
      <div className="modal">
        <h3>No quiz available.</h3>
        <button onClick={onClose}>Close</button>
      </div>
    );
  }

  return (
    <div className="modal">
      <button onClick={onClose}>Close</button>

      {quiz.map((q, qIndex) => (
        <div key={q.id} style={{ marginBottom: "25px" }}>
          <h4>{q.question}</h4>

          {q.options.map((opt, optIndex) => (
            <button
              key={optIndex}
              onClick={() => handleAnswer(qIndex, optIndex)}
              style={{
                display: "block",
                margin: "6px 0",
                padding: "8px",
                cursor: "pointer",
                ...getOptionStyle(qIndex, opt, optIndex)
              }}
            >
              {opt.text}
            </button>
          ))}

          {answers[qIndex] !== undefined && (
            <p style={{ fontSize: "13px", color: "#555" }}>
              {q.explanation}
            </p>
          )}
        </div>
      ))}
    </div>
  );
}