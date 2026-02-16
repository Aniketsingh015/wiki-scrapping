import { useEffect, useState } from "react";
import { generateQuiz, fetchHistory } from "../api/quizApi";
import GenerateQuiz from "../components/GenerateQuiz";
import HistoryList from "../components/HistoryList";
import QuizModal from "../components/QuizModal";

export default function Home() {
  const [history, setHistory] = useState([]);
  const [selectedArticle, setSelectedArticle] = useState(null);

  const loadHistory = async () => {
    const res = await fetchHistory();
    setHistory(res.data);
  };

  useEffect(() => {
    loadHistory();
  }, []);

  const handleGenerate = async (url) => {
    try {
      await generateQuiz(url);
      alert("Quiz generated successfully!");
      loadHistory();
    } catch {
      alert("Error generating quiz");
    }
  };

  return (
    <div>
      <h1>Wiki Quiz Generator</h1>

      <GenerateQuiz onGenerate={handleGenerate} />

      <HistoryList history={history} onSelect={setSelectedArticle} />

      {selectedArticle && (
        <QuizModal
          articleId={selectedArticle}
          onClose={() => setSelectedArticle(null)}
        />
      )}
    </div>
  );
}