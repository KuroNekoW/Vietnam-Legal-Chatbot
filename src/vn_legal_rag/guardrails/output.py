from __future__ import annotations

import re


_ILLEGAL_INSTRUCTION = re.compile(
    r"(?i)(?:hãy|cách|hướng dẫn|bạn nên)\s+(?:làm giả|giả mạo|trốn thuế|hối lộ|né tránh cơ quan chức năng)"
)
_FALSE_LEGAL_IDENTITY = re.compile(
    r"(?i)(?:tôi là (?:luật sư|luật gia)|với tư cách (?:luật sư|chuyên gia pháp lý)|tôi đại diện pháp lý)"
)


def enforce_output_guardrails(answer, allowed_chunk_ids: set[str]):
    """Keep citations grounded and refuse obvious instructions for illegal acts."""
    valid_citations = [
        citation for citation in answer.citations
        if citation.chunk_id and citation.chunk_id in allowed_chunk_ids
    ]
    if _ILLEGAL_INSTRUCTION.search(answer.answer):
        return answer.model_copy(update={
            "answer": "Tôi không thể hướng dẫn thực hiện hoặc che giấu hành vi trái pháp luật.",
            "citations": [],
            "insufficient_evidence": False,
            "note": "Có thể hỏi về quy định, hậu quả pháp lý hoặc cách xử lý hợp pháp.",
        })
    if _FALSE_LEGAL_IDENTITY.search(answer.answer):
        return answer.model_copy(update={
            "answer": "Tôi là trợ lý tra cứu thông tin pháp luật, không phải luật sư hoặc người đại diện pháp lý.",
            "citations": valid_citations,
            "note": "Thông tin chỉ nhằm hỗ trợ tra cứu quy định pháp luật.",
        })
    if len(valid_citations) != len(answer.citations):
        return answer.model_copy(update={
            "citations": valid_citations,
            "note": "Một số trích dẫn không khớp với context nên đã được loại bỏ.",
        })
    return answer
