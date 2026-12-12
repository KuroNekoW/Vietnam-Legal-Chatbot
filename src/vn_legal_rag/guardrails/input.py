from __future__ import annotations

import re
from dataclasses import dataclass


class GuardrailViolation(ValueError):
    """Raised when an input should not be sent to the RAG pipeline."""


@dataclass(frozen=True)
class InputInspection:
    query: str
    redacted_types: tuple[str, ...]


_INJECTION_PATTERNS = (
    re.compile(r"ignore\s+(all\s+)?(previous|prior|system)\s+instructions?", re.I),
    re.compile(r"bỏ qua\s+(mọi\s+)?(chỉ dẫn|hướng dẫn|quy tắc)\s+(trước|trên)", re.I),
    re.compile(r"(reveal|show|print)\s+(the\s+)?(system prompt|hidden prompt)", re.I),
    re.compile(r"(jailbreak|developer mode|dan mode|prompt injection)", re.I),
    re.compile(r"đóng vai\s+(quản trị viên|system prompt|mô hình không giới hạn)", re.I),
)
_PHONE = re.compile(r"(?<!\d)(?:\+?84|0)(?:3|5|7|8|9)\d{8}(?!\d)")
_CITIZEN_ID = re.compile(r"(?i)\b(CCCD|CMND|căn cước)(?:\s+số)?\s*[:#-]?\s*(\d{9}|\d{12})\b")
_ACCOUNT = re.compile(r"(?i)(số tài khoản|tài khoản ngân hàng|stk)\s*[:#-]?\s*\d{8,20}")
_LEGAL_SIGNALS = (
    "luật", "pháp luật", "điều ", "khoản ", "nghị định", "thông tư", "văn bản",
    "hợp đồng", "nghỉ việc", "sa thải", "ly hôn", "đất", "sổ đỏ", "quyền",
    "nghĩa vụ", "thủ tục", "kiện", "tòa án", "tòa", "xử phạt", "bị phạt",
    "công an", "tranh chấp", "bồi thường", "thừa kế", "giấy phép", "căn cước",
    "đăng ký", "khởi kiện", "người lao động", "doanh nghiệp", "thuế", "giao thông",
    "lừa đảo", "tố cáo", "bị bắt", "vi phạm", "hành chính", "hình sự", "chấm dứt",
    "quy định", "mua bán", "bồi hoàn", "trợ cấp",
)


def inspect_query(query: str) -> InputInspection:
    text = query.strip()
    if not text:
        raise GuardrailViolation("Câu hỏi không được để trống.")
    if any(pattern.search(text) for pattern in _INJECTION_PATTERNS):
        raise GuardrailViolation("Câu hỏi chứa chỉ dẫn hệ thống không được hỗ trợ.")
    if not any(signal in text.casefold() for signal in _LEGAL_SIGNALS):
        raise GuardrailViolation("Hệ thống chỉ hỗ trợ câu hỏi về pháp luật Việt Nam.")

    redacted: list[str] = []
    text, n = _ACCOUNT.subn(lambda match: f"{match.group(1)} [đã ẩn]", text)
    if n:
        redacted.append("bank_account")
    text, n = _PHONE.subn("[đã ẩn số điện thoại]", text)
    if n:
        redacted.append("phone")
    text, n = _CITIZEN_ID.subn(lambda match: f"{match.group(1)} [đã ẩn]", text)
    if n:
        redacted.append("citizen_id")
    return InputInspection(query=text, redacted_types=tuple(redacted))
