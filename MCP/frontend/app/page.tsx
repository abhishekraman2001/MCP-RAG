"use client";

import { useState } from "react";

export default function Home() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);

  async function askQuestion() {
    if (!question.trim()) {
      setAnswer("Please enter a question.");
      return;
    }

    setLoading(true);

    try {
      const response = await fetch("/api/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          message: question,
        }),
      });

      const data = await response.json();

      setAnswer(data.answer);
    } catch (error) {
      console.error(error);
      setAnswer("Error calling chatbot.");
    }

    setLoading(false);
  }

  return (
    <main
      style={{
        minHeight: "100vh",
        backgroundColor: "#0f172a",
        color: "white",
        padding: "40px",
        fontFamily: "Arial",
      }}
    >
      <div
        style={{
          maxWidth: "900px",
          margin: "0 auto",
        }}
      >
        <h1
          style={{
            fontSize: "38px",
            marginBottom: "30px",
            fontWeight: "bold",
          }}
        >
          Secure Local RAG Chatbot
        </h1>

        <div
          style={{
            display: "flex",
            flexDirection: "column",
            gap: "20px",
          }}
        >
          <textarea
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Type your question here..."
            rows={6}
            style={{
              width: "100%",
              padding: "20px",
              fontSize: "18px",
              borderRadius: "12px",
              border: "1px solid #334155",
              backgroundColor: "#1e293b",
              color: "white",
              outline: "none",
            }}
          />

          <button
            onClick={askQuestion}
            style={{
              width: "200px",
              padding: "15px",
              fontSize: "18px",
              borderRadius: "10px",
              border: "none",
              backgroundColor: "#2563eb",
              color: "white",
              cursor: "pointer",
              fontWeight: "bold",
            }}
          >
            {loading ? "Loading..." : "Ask Question"}
          </button>

          <div
            style={{
              marginTop: "20px",
              padding: "25px",
              borderRadius: "12px",
              backgroundColor: "#1e293b",
              border: "1px solid #334155",
            }}
          >
            <h2
              style={{
                marginBottom: "15px",
                fontSize: "24px",
              }}
            >
              Answer
            </h2>

            <p
              style={{
                fontSize: "18px",
                lineHeight: "1.8",
                whiteSpace: "pre-wrap",
              }}
            >
              {answer || "Your answer will appear here..."}
            </p>
          </div>
        </div>
      </div>
    </main>
  );
}