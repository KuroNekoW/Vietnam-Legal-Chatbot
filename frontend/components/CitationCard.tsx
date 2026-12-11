"use client";

import { useState } from "react";

import {
  fetchChunk,
  type AnswerCitation,
  type ChunkDetail,
} from "@/lib/api";

interface CitationCardProps {
  citation: AnswerCitation;
  index: number;
}

export default function CitationCard({
  citation,
  index,
}: CitationCardProps) {
  const [sourceOpen, setSourceOpen] = useState(false);
  const [sourceLoading, setSourceLoading] = useState(false);
  const [sourceError, setSourceError] = useState<string | null>(null);
  const [chunkDetail, setChunkDetail] = useState<ChunkDetail | null>(null);

  const hasLocation =
    citation.article || citation.clause || citation.point;

  async function handleToggleSource() {
    if (!citation.chunk_id) {
      return;
    }

    if (sourceOpen) {
      setSourceOpen(false);
      return;
    }

    setSourceOpen(true);

    if (chunkDetail || sourceLoading) {
      return;
    }

    setSourceLoading(true);
    setSourceError(null);

    try {
      const detail = await fetchChunk(citation.chunk_id);
      setChunkDetail(detail);
    } catch (err) {
      const message =
        err instanceof Error
          ? err.message
          : "Không thể tải nội dung điều luật gốc.";
      setSourceError(message);
    } finally {
      setSourceLoading(false);
    }
  }

  const safeUrl =
    chunkDetail?.url &&
    (chunkDetail.url.startsWith("https://") ||
      chunkDetail.url.startsWith("http://"))
      ? chunkDetail.url
      : null;

  return (
    <details className="citation-card">
      <summary className="citation-summary">
        <span className="citation-index">
          {index}
        </span>

        <span className="citation-title">
          {citation.title}
        </span>
      </summary>

      <div className="citation-body">
        {hasLocation && (
          <div className="citation-location">
            {citation.article && (
              <span>{citation.article}</span>
            )}

            {citation.clause && (
              <span>{citation.clause}</span>
            )}

            {citation.point && (
              <span>{citation.point}</span>
            )}
          </div>
        )}

        {citation.issuance_date && (
          <div className="citation-meta">
            Ngày ban hành: {citation.issuance_date}
          </div>
        )}

        {citation.document_id !== null && (
          <div className="citation-meta">
            Mã văn bản: {citation.document_id}
          </div>
        )}

        {citation.chunk_id && (
          <div className="citation-meta">
            Mã đoạn trích: {citation.chunk_id}
          </div>
        )}

        {citation.chunk_id && (
          <div className="citation-source-actions">
            <button
              type="button"
              className="citation-source-btn"
              onClick={() => void handleToggleSource()}
            >
              {sourceOpen
                ? "Ẩn nội dung gốc"
                : "Xem nội dung gốc"}
            </button>
          </div>
        )}

        {sourceOpen && (
          <div className="citation-source-box">
            {sourceLoading && (
              <div className="citation-source-status">
                Đang tải nội dung văn bản...
              </div>
            )}

            {sourceError && (
              <div className="citation-source-error">
                {sourceError}
              </div>
            )}

            {chunkDetail && (
              <>
                {(chunkDetail.legal_type ||
                  chunkDetail.issuing_authority) && (
                  <div className="citation-source-meta">
                    {[
                      chunkDetail.legal_type,
                      chunkDetail.issuing_authority,
                    ]
                      .filter(Boolean)
                      .join(" · ")}
                  </div>
                )}

                <div className="citation-source-text">
                  {chunkDetail.text}
                </div>

                {safeUrl && (
                  <a
                    href={safeUrl}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="citation-source-link"
                  >
                    Mở văn bản nguồn
                  </a>
                )}
              </>
            )}
          </div>
        )}
      </div>
    </details>
  );
}
