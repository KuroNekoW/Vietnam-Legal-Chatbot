export interface AnswerCitation {
  chunk_id: string | null;
  document_id: number | null;
  title: string;
  article: string | null;
  clause: string | null;
  point: string | null;
  issuance_date: string | null;
}

export interface LegalAnswer {
  answer: string;
  citations: AnswerCitation[];
  insufficient_evidence: boolean;
  note: string | null;
}

export interface ChatRequest {
  query: string;
}

export interface ChatResponse {
  query: string;
  normalized_query: string | null;

  retrieved_count: number;
  reranked_count: number;

  selected_document_count: number;
  selected_chunk_count: number;

  answer: LegalAnswer;
  latency_ms: Record<string, number>;
  token_usage: Record<string, number> | null;
  redacted_pii: string[];
}

export type ChatProgress = { stage: string };

export interface ChunkDetail {
  chunk_id: string;
  document_id: number | null;
  title: string | null;
  legal_type: string | null;
  legal_sectors: string | null;
  issuing_authority: string | null;
  issuance_date: string | null;
  article: string | null;
  clause: string | null;
  point: string | null;
  url: string | null;
  signers: string | null;
  text: string;
}

declare const process: {
  env: {
    NEXT_PUBLIC_API_URL?: string;
  };
};

const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_URL ||
  "http://127.0.0.1:8000";

export async function sendChat(
  query: string,
): Promise<ChatResponse> {
  const response = await fetch(
    `${API_BASE_URL}/api/chat`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        query,
      } satisfies ChatRequest),
    },
  );

  if (!response.ok) {
    let message = `API error: ${response.status}`;

    try {
      const errorData = await response.json();

      if (typeof errorData?.detail === "string") {
        message = errorData.detail;
      }
    } catch {
      // Keep fallback error message.
    }

    throw new Error(message);
  }

  return response.json() as Promise<ChatResponse>;
}

export async function sendChatStream(
  query: string,
  onProgress: (progress: ChatProgress) => void,
): Promise<ChatResponse> {
  const response = await fetch(`${API_BASE_URL}/api/chat/stream`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ query } satisfies ChatRequest),
    cache: "no-store",
  });

  if (!response.ok) {
    let message = `API error: ${response.status}`;
    try {
      const errorData = await response.json();
      if (typeof errorData?.detail === "string") message = errorData.detail;
    } catch {
      // Keep fallback error message.
    }
    throw new Error(message);
  }
  if (!response.body) throw new Error("Trình duyệt không hỗ trợ SSE streaming.");

  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";
  let result: ChatResponse | null = null;
  let streamError: string | null = null;

  const consumeBlock = (block: string) => {
    let event = "message";
    const data: string[] = [];
    for (const line of block.split(/\r?\n/)) {
      if (line.startsWith("event:")) event = line.slice(6).trim();
      else if (line.startsWith("data:")) data.push(line.slice(5).trimStart());
    }
    if (!data.length) return;
    const payload = JSON.parse(data.join("\n"));
    if (event === "progress") onProgress(payload as ChatProgress);
    if (event === "result") result = payload as ChatResponse;
    if (event === "error") streamError = payload.detail ?? "Không thể xử lý câu hỏi.";
  };

  while (true) {
    const { value, done } = await reader.read();
    buffer += decoder.decode(value, { stream: !done });
    const blocks = buffer.split(/\r?\n\r?\n/);
    buffer = blocks.pop() ?? "";
    for (const block of blocks) consumeBlock(block);
    if (done) break;
  }
  if (buffer.trim()) consumeBlock(buffer);
  if (streamError) throw new Error(streamError);
  if (!result) throw new Error("SSE kết thúc mà không có kết quả trả lời.");
  return result;
}

export async function fetchChunk(
  chunkId: string,
): Promise<ChunkDetail> {
  const response = await fetch(
    `${API_BASE_URL}/api/chunks/${encodeURIComponent(chunkId)}`,
    {
      method: "GET",
    },
  );

  if (!response.ok) {
    let message = `API error: ${response.status}`;

    try {
      const errorData = await response.json();

      if (typeof errorData?.detail === "string") {
        message = errorData.detail;
      }
    } catch {
      // Keep fallback error message.
    }

    throw new Error(message);
  }

  return response.json() as Promise<ChunkDetail>;
}
