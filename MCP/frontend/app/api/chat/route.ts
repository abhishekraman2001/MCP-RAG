import { NextRequest, NextResponse } from "next/server";

export async function POST(req: NextRequest) {
  try {
    const body = await req.json();
    const userMessage = body.message || body.question || "";

    if (!userMessage) {
      return NextResponse.json({ answer: "No question provided." }, { status: 400 });
    }

    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 60000);

    const ragResponse = await fetch("http://127.0.0.1:8000/ask", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ question: userMessage }),
      signal: controller.signal,
    });

    clearTimeout(timeout);

    if (!ragResponse.ok) {
      return NextResponse.json({
        answer: `RAG API error: ${ragResponse.status}`,
      });
    }

    const ragData = await ragResponse.json();

    return NextResponse.json({
      answer: ragData.answer || "No answer returned from RAG API.",
      sources: ragData.sources || [],
    });

  } catch (error: any) {
    console.error("Chat route error:", error);

    return NextResponse.json({
      answer: "Chatbot error: RAG API or Ollama is not responding.",
    }, { status: 500 });
  }
}