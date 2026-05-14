"use client";

import { useState } from "react";

export default function ChatPage() {
  const [message, setMessage] = useState("");
  const [response, setResponse] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  async function sendMessage() {
    if (!message.trim()) return;

    setLoading(true);
    try {
      const res = await fetch("/api/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ message }),
      });

      const data = await res.json();
      setResponse(data);
    } catch {
      setResponse({ error: "Failed to call chat API" });
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={{ padding: 24, fontFamily: "Arial", color: "white" }}>
      <h1>Chat UI</h1>

      <div style={{ display: "flex", gap: 12, marginBottom: 20 }}>
        <input
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          placeholder="Type your question here..."
          style={{
            width: 420,
            padding: 10,
            border: "1px solid #999",
            borderRadius: 6,
            backgroundColor: "white",
            color: "black",
          }}
        />
        <button
          onClick={sendMessage}
          style={{
            padding: "10px 16px",
            borderRadius: 6,
            backgroundColor: "#2563eb",
            color: "white",
            cursor: "pointer",
            border: "none",
          }}
        >
          {loading ? "Sending..." : "Send"}
        </button>
      </div>

      <div style={{ marginBottom: 16 }}>
        <button
          onClick={() => setMessage("search latest MCP tools")}
          style={{ marginRight: 8, padding: "8px 12px", cursor: "pointer" }}
        >
          Web Search Demo
        </button>
        <button
          onClick={() => setMessage("find flights from atlanta to dallas")}
          style={{ marginRight: 8, padding: "8px 12px", cursor: "pointer" }}
        >
          Flight Demo
        </button>
        <button
          onClick={() => setMessage("get customer details")}
          style={{ padding: "8px 12px", cursor: "pointer" }}
        >
          Oracle Demo
        </button>
      </div>

      <h2>Final Answer</h2>
      <div
        style={{
          background: "#111",
          color: "#ddd",
          padding: 16,
          borderRadius: 8,
          marginBottom: 20,
          minHeight: 60,
        }}
      >
        {response?.final_answer || "No answer yet"}
      </div>

      <h2>Technical Details</h2>
      <pre
        style={{
          background: "#111",
          color: "#ddd",
          padding: 16,
          borderRadius: 8,
          whiteSpace: "pre-wrap",
          overflowX: "auto",
        }}
      >
        {response ? JSON.stringify(response, null, 2) : "No response yet"}
      </pre>
    </div>
  );
}