"use client";

import { useEffect, useState } from "react";

type Source = {
  id: number;
  name: string;
  type: string;
  status?: string;
  last_tested_at?: string | null;
  created_at?: string;
};

export default function AdminPage() {
  const [name, setName] = useState("");
  const [type, setType] = useState("web_search");
  const [configText, setConfigText] = useState('{"provider":"mock"}');
  const [sources, setSources] = useState<Source[]>([]);
  const [message, setMessage] = useState("");

  const API_BASE = "http://127.0.0.1:8001";

  async function loadSources() {
    try {
      const res = await fetch(`${API_BASE}/sources`);
      const data = await res.json();
      setSources(data);
    } catch {
      setMessage("Failed to load sources");
    }
  }

  useEffect(() => {
    loadSources();
  }, []);

  async function addSource() {
    setMessage("");
    try {
      const config = JSON.parse(configText);

      const res = await fetch(`${API_BASE}/sources`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          name,
          type,
          config,
        }),
      });

      const data = await res.json();

      if (!res.ok) {
        setMessage(data.detail || "Failed to add source");
        return;
      }

      setMessage(`Added source with id ${data.id}`);
      setName("");
      setConfigText('{"provider":"mock"}');
      loadSources();
    } catch {
      setMessage("Invalid JSON in config");
    }
  }

  async function testSource(id: number) {
    setMessage("");
    try {
      const res = await fetch(`${API_BASE}/sources/${id}/test`, {
        method: "POST",
      });
      const data = await res.json();

      if (!res.ok) {
        setMessage(data.detail || "Test failed");
        return;
      }

      setMessage(`Source ${id} test status: ${data.status}`);
      loadSources();
    } catch {
      setMessage("Failed to test source");
    }
  }

  return (
    <div style={{ padding: 24, fontFamily: "Arial" }}>
      <h1>Admin UI</h1>

      <div style={{ marginBottom: 24, border: "1px solid #ccc", padding: 16 }}>
        <h2>Add Source</h2>

        <div style={{ marginBottom: 12 }}>
          <label>Name: </label>
          <input value={name} onChange={(e) => setName(e.target.value)} />
        </div>

        <div style={{ marginBottom: 12 }}>
          <label>Type: </label>
          <select value={type} onChange={(e) => setType(e.target.value)}>
            <option value="web_search">web_search</option>
            <option value="flight_search">flight_search</option>
            <option value="oracle">oracle</option>
          </select>
        </div>

        <div style={{ marginBottom: 12 }}>
          <label>Config JSON:</label>
          <br />
          <textarea
            rows={6}
            cols={60}
            value={configText}
            onChange={(e) => setConfigText(e.target.value)}
          />
        </div>

        <button onClick={addSource}>Add Source</button>
      </div>

      <div style={{ marginBottom: 12 }}>
        <button onClick={loadSources}>Refresh Sources</button>
      </div>

      {message && <p><b>{message}</b></p>}

      <h2>Sources</h2>
      <table border={1} cellPadding={8} style={{ borderCollapse: "collapse" }}>
        <thead>
          <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Type</th>
            <th>Status</th>
            <th>Last Tested</th>
            <th>Action</th>
          </tr>
        </thead>
        <tbody>
          {sources.map((source) => (
            <tr key={source.id}>
              <td>{source.id}</td>
              <td>{source.name}</td>
              <td>{source.type}</td>
              <td>{source.status || "unknown"}</td>
              <td>{source.last_tested_at || "-"}</td>
              <td>
                <button onClick={() => testSource(source.id)}>Test</button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}