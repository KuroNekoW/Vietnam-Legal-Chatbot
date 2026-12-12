from __future__ import annotations

import hmac
import threading
import time
from collections import deque

from fastapi import HTTPException, Request

from vn_legal_rag.config import CHAT_API_KEY, CHAT_RATE_LIMIT_PER_MINUTE


_rate_lock = threading.Lock()
_requests_by_client: dict[str, deque[float]] = {}


def enforce_request_access(request: Request, supplied_api_key: str | None) -> None:
    if CHAT_API_KEY and not hmac.compare_digest(supplied_api_key or "", CHAT_API_KEY):
        raise HTTPException(status_code=401, detail="API key không hợp lệ hoặc bị thiếu.")

    client_id = request.client.host if request.client else "unknown"
    now = time.monotonic()
    with _rate_lock:
        timestamps = _requests_by_client.setdefault(client_id, deque())
        while timestamps and now - timestamps[0] >= 60:
            timestamps.popleft()
        if len(timestamps) >= CHAT_RATE_LIMIT_PER_MINUTE:
            raise HTTPException(status_code=429, detail="Đã vượt giới hạn yêu cầu. Vui lòng thử lại sau.")
        timestamps.append(now)
        if len(_requests_by_client) > 10_000:
            stale = [key for key, values in _requests_by_client.items()
                     if not values or now - values[-1] >= 60]
            for key in stale:
                _requests_by_client.pop(key, None)
