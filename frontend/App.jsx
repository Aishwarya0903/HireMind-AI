import React, { useState } from "react";
import axios from "axios";

export default function App() {
  const [role, setRole] = useState("");
  const [company, setCompany] = useState("");
  const [experience, setExperience] = useState("Fresher");
  const [questions, setQuestions] = useState([]);
  const [score, setScore] = useState(null);
  const [loading, setLoading] = useState(false);

  const generateInterview = async () => {
    setLoading(true);

    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/generate-interview",
        {
          role,
          company,
          experience,
        }
      );

      setQuestions(response.data.questions);
      setScore(response.data.score);
    } catch (err) {
      alert("Backend not running");
    }

    setLoading(false);
  };

  return (
    <div className="container">
      <div className="overlay">
        <div className="card">
          <h1>HireMind AI</h1>

          <p className="subtitle">
            Multi-Agent Interview Intelligence Platform
          </p>

          <div className="grid">
            <input
              placeholder="Target Role"
              value={role}
              onChange={(e) => setRole(e.target.value)}
            />

            <input
              placeholder="Target Company"
              value={company}
              onChange={(e) => setCompany(e.target.value)}
            />
          </div>

          <select
            value={experience}
            onChange={(e) => setExperience(e.target.value)}
          >
            <option>Fresher</option>
            <option>1-2 Years</option>
            <option>3-5 Years</option>
            <option>Senior Engineer</option>
          </select>

          <button onClick={generateInterview}>
            {loading ? "Generating AI Interview..." : "Generate Interview"}
          </button>

          {score && (
            <div className="scoreBox">
              <h2>AI Readiness Score</h2>
              <p>{score}/100</p>
            </div>
          )}

          <div className="questions">
            {questions.map((q, index) => (
              <div className="questionCard" key={index}>
                <span className="badge">{q.difficulty}</span>

                <h3>Question {index + 1}</h3>

                <p>{q.question}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}