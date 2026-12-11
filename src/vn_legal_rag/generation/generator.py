from __future__ import annotations

import json
import re
from typing import Any

from vn_legal_rag.context.models import ContextChunk, ContextResult
from vn_legal_rag.generation.models import AnswerCitation, LegalAnswer
from vn_legal_rag.generation.prompt import (
    build_system_prompt,
    build_user_prompt,
)

_CHUNK_ID_TAG_PATTERN = re.compile(r"\[chunk_id:\s*([^\]]+)\]")


class AnswerGenerator:
    """
    Generate structured legal answers using the local LLM.

    Responsibilities:
        - build system/user prompts;
        - call LocalLLM;
        - validate the returned JSON against LegalAnswer;
        - verify citations against the provided context.

    The generator does not perform retrieval or context selection.
    """

    def __init__(
        self,
        llm: Any,
        *,
        max_tokens: int = 768,
        temperature: float = 0.0,
    ) -> None:
        self.llm = llm
        self.max_tokens = max_tokens
        self.temperature = temperature

    def generate(
        self,
        *,
        query: str,
        context: ContextResult | str,
    ) -> LegalAnswer:
        """
        Generate a structured answer from a query and selected context.
        """
        if not query or not query.strip():
            raise ValueError(
                "query must not be empty"
            )

        context_text = self._prepare_context(
            context
        )

        if not context_text:
            return LegalAnswer(
                answer=(
                    "Không có đủ thông tin pháp lý trong "
                    "context được cung cấp để trả lời câu hỏi."
                ),
                citations=[],
                insufficient_evidence=True,
                note=(
                    "Context đầu vào không chứa nội dung pháp lý "
                    "để làm căn cứ trả lời."
                ),
            )

        system_prompt = build_system_prompt()

        user_prompt = build_user_prompt(
            query=query,
            context=context_text,
        )

        response_schema = (
            LegalAnswer.model_json_schema()
        )

        raw_response = self.llm.generate(
            prompt=user_prompt,
            system_prompt=system_prompt,
            response_schema=response_schema,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
        )

        try:
            answer = self._validate_response(raw_response)
        except (ValueError, TypeError):
            repair_prompt = (
                "Sửa đầu ra sau thành JSON hợp lệ đúng schema. Giữ nguyên nội dung có căn cứ, "
                "không thêm thông tin pháp luật. Chỉ trả JSON.\n\n"
                f"Schema: {json.dumps(response_schema, ensure_ascii=False)}\n"
                f"Đầu ra lỗi: {raw_response}"
            )
            repaired = self.llm.generate(
                prompt=repair_prompt,
                system_prompt=system_prompt,
                response_schema=response_schema,
                max_tokens=self.max_tokens,
                temperature=0.0,
            )
            answer = self._validate_response(repaired)

        return self._verify_citations(
            answer=answer,
            context=context,
            context_text=context_text,
        )

    @staticmethod
    def _prepare_context(
        context: ContextResult | str,
    ) -> str:
        if isinstance(
            context,
            ContextResult,
        ):
            return context.rendered_text.strip()

        if isinstance(context, str):
            return context.strip()

        raise TypeError(
            "context must be ContextResult or str"
        )

    @staticmethod
    def _validate_response(
        raw_response: Any,
    ) -> LegalAnswer:
        """
        Convert the LocalLLM response into LegalAnswer.

        LocalLLM normally returns a dict after JSON parsing, but this
        also accepts a JSON string for robustness.
        """
        if isinstance(
            raw_response,
            LegalAnswer,
        ):
            return raw_response

        if isinstance(
            raw_response,
            dict,
        ):
            return LegalAnswer.model_validate(
                raw_response
            )

        if isinstance(
            raw_response,
            str,
        ):
            try:
                data = json.loads(
                    raw_response
                )
            except json.JSONDecodeError as exc:
                raise ValueError(
                    "LLM returned invalid JSON."
                ) from exc

            return LegalAnswer.model_validate(
                data
            )

        raise TypeError(
            "Unsupported LLM response type: "
            f"{type(raw_response).__name__}"
        )

    @classmethod
    def _verify_citations(
        cls,
        *,
        answer: LegalAnswer,
        context: ContextResult | str,
        context_text: str,
    ) -> LegalAnswer:
        """
        Verify that citations point to evidence actually present in context
        and ground citation metadata from ContextChunk when available.
        """
        if not answer.citations:
            return answer

        if isinstance(context, ContextResult):
            chunks = list(context.iter_chunks())
            chunk_map = {
                chunk.chunk_id.strip(): chunk
                for chunk in chunks
                if chunk.chunk_id and chunk.chunk_id.strip()
            }

            verified: list[AnswerCitation] = []
            seen_keys: set[tuple] = set()
            dropped_count = 0

            for citation in answer.citations:
                cid = (
                    citation.chunk_id.strip()
                    if citation.chunk_id
                    else ""
                )
                matched = chunk_map.get(cid) if cid else None

                if matched is None and not cid:
                    matched = cls._match_chunk_by_metadata(
                        citation, chunks
                    )

                if matched is None:
                    dropped_count += 1
                    continue

                grounded = AnswerCitation(
                    chunk_id=matched.chunk_id,
                    document_id=matched.document_id,
                    title=(
                        matched.title.strip()
                        if matched.title and matched.title.strip()
                        else citation.title
                    ),
                    article=matched.article,
                    clause=matched.clause,
                    point=matched.point,
                    issuance_date=matched.issuance_date,
                )

                dedup_key = (
                    grounded.chunk_id,
                    grounded.document_id,
                    grounded.article,
                    grounded.clause,
                    grounded.point,
                )
                if dedup_key not in seen_keys:
                    seen_keys.add(dedup_key)
                    verified.append(grounded)

            return answer.model_copy(
                update={
                    "citations": verified,
                    "note": cls._append_drop_warning(
                        answer.note, dropped_count
                    ),
                }
            )

        # Raw string context: verify chunk_id only if [chunk_id: ...] tags exist.
        allowed_ids = {
            match.strip()
            for match in _CHUNK_ID_TAG_PATTERN.findall(context_text)
            if match.strip()
        }
        if not allowed_ids:
            return answer

        verified_raw: list[AnswerCitation] = []
        seen_raw_ids: set[str] = set()
        dropped_count = 0

        for citation in answer.citations:
            cid = (
                citation.chunk_id.strip()
                if citation.chunk_id
                else ""
            )
            if cid and cid in allowed_ids:
                if cid not in seen_raw_ids:
                    seen_raw_ids.add(cid)
                    verified_raw.append(
                        citation.model_copy(update={"chunk_id": cid})
                    )
            else:
                dropped_count += 1

        return answer.model_copy(
            update={
                "citations": verified_raw,
                "note": cls._append_drop_warning(
                    answer.note, dropped_count
                ),
            }
        )

    @staticmethod
    def _append_drop_warning(
        note: str | None,
        dropped_count: int,
    ) -> str | None:
        if dropped_count <= 0:
            return note

        warning = (
            f"Đã loại bỏ {dropped_count} trích dẫn không khớp "
            f"với ngữ cảnh được cung cấp."
        )
        return (
            f"{note.strip()} {warning}".strip()
            if note and note.strip()
            else warning
        )

    @staticmethod
    def _match_chunk_by_metadata(
        citation: AnswerCitation,
        chunks: list[ContextChunk],
    ) -> ContextChunk | None:
        """
        Deterministically match a chunk_id-less citation only when metadata
        unambiguously identifies a single ContextChunk.
        """
        norm_title = (citation.title or "").strip().casefold()
        norm_article = (citation.article or "").strip().casefold()
        norm_clause = (citation.clause or "").strip().casefold()
        norm_point = (citation.point or "").strip().casefold()

        candidates: list[ContextChunk] = []
        for chunk in chunks:
            if (
                citation.document_id is not None
                and chunk.document_id != citation.document_id
            ):
                continue

            chunk_title = (chunk.title or "").strip().casefold()
            if (
                citation.document_id is None
                and norm_title
                and chunk_title != norm_title
            ):
                continue

            if norm_article:
                chunk_article = (chunk.article or "").strip().casefold()
                if not chunk_article.startswith(norm_article):
                    continue

            if norm_clause:
                chunk_clause = (chunk.clause or "").strip().casefold()
                if not chunk_clause.startswith(norm_clause):
                    continue

            if norm_point:
                chunk_point = (chunk.point or "").strip().casefold()
                if not chunk_point.startswith(norm_point):
                    continue

            candidates.append(chunk)

        if len(candidates) == 1:
            return candidates[0]

        return None


__all__ = [
    "AnswerGenerator",
]
