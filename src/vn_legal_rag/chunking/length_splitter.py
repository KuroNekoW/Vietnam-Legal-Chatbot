from __future__ import annotations

from copy import deepcopy
import hashlib


class LengthSplitter:
    """
    Final splitter.

    Split long chunks into retrieval-sized chunks.

    Responsibilities
    -----------------
    - Split chunks by length
    - Maintain final character positions
    - Generate the FINAL globally unique chunk_id

    The final chunk_id is generated only here.
    """

    def __init__(
        self,
        chunk_size: int = 1000,
        overlap: int = 200,
        max_tokens: int | None = None,
    ):

        if chunk_size <= 0:
            raise ValueError(
                "chunk_size must be > 0"
            )

        if overlap < 0:
            raise ValueError(
                "overlap must be >= 0"
            )

        if overlap >= chunk_size:
            raise ValueError(
                "overlap must be smaller than chunk_size"
            )
        if max_tokens is not None and max_tokens <= 0:
            raise ValueError("max_tokens must be > 0")
        if max_tokens is not None and overlap >= max_tokens:
            raise ValueError("token overlap must be smaller than max_tokens")

        self.chunk_size = chunk_size
        self.overlap = overlap
        self.max_tokens = max_tokens
        self._tokenizer = None
        self._tokenizer_loaded = False

    # ======================================================
    # Public
    # ======================================================

    def split(
        self,
        chunk,
    ):

        text = chunk.text
        if self.max_tokens is not None:
            yield from self._split_by_tokens(chunk, text)
            return

        # ==================================================
        # Already short enough
        # ==================================================

        if len(text) <= self.chunk_size:

            final_chunk = deepcopy(
                chunk
            )

            final_chunk.sub_chunk_index = 0

            final_chunk.chunk_id = (
                self._generate_chunk_id(
                    final_chunk
                )
            )

            yield final_chunk

            return

        # ==================================================
        # Length split
        # ==================================================

        start = 0
        sub_index = 0

        while start < len(text):

            end = min(
                start + self.chunk_size,
                len(text),
            )

            chunk_text = text[
                start:end
            ]

            new_chunk = deepcopy(
                chunk
            )

            # ------------------------------------------------
            # Content
            # ------------------------------------------------

            new_chunk.text = chunk_text

            # ------------------------------------------------
            # Position
            #
            # chunk.start_char is relative to Article.
            # ------------------------------------------------

            new_chunk.start_char = (
                chunk.start_char
                + start
            )

            new_chunk.end_char = (
                chunk.start_char
                + end
            )

            # ------------------------------------------------
            # Sub chunk index
            # ------------------------------------------------

            new_chunk.sub_chunk_index = (
                sub_index
            )

            # ------------------------------------------------
            # FINAL ID
            # ------------------------------------------------

            new_chunk.chunk_id = (
                self._generate_chunk_id(
                    new_chunk
                )
            )

            yield new_chunk

            # ------------------------------------------------
            # Finished
            # ------------------------------------------------

            if end == len(text):

                break

            # ------------------------------------------------
            # Overlap
            # ------------------------------------------------

            start = (
                end - self.overlap
            )

            sub_index += 1

    def _split_by_tokens(self, chunk, text: str):
        """Split using the exact tokenizer configured for E5 embeddings."""
        if not self._tokenizer_loaded:
            try:
                from transformers import AutoTokenizer
                from vn_legal_rag.config import EMBEDDING_MODEL
                self._tokenizer = AutoTokenizer.from_pretrained(
                    EMBEDDING_MODEL
                )
            except (ImportError, OSError, RuntimeError) as exc:
                raise RuntimeError(
                    "Token-aware chunking requires the tokenizer for "
                    f"{EMBEDDING_MODEL}. Install transformers and make the tokenizer available."
                ) from exc
            self._tokenizer_loaded = True
        tokenizer = self._tokenizer
        ids = tokenizer(text, add_special_tokens=False, return_offsets_mapping=True)
        spans = [tuple(x) for x in ids["offset_mapping"] if x[1] > x[0]]
        if not spans:
            final = deepcopy(chunk)
            final.sub_chunk_index = 0
            final.chunk_id = self._generate_chunk_id(final)
            yield final
            return
        prefix_parts = [
            getattr(chunk, "article", None),
            getattr(chunk, "clause", None),
            getattr(chunk, "point", None),
        ]
        prefix = "\n".join(str(value).strip() for value in prefix_parts if value and str(value).strip())
        prefix = f"passage: {prefix}\n" if prefix else "passage: "
        prefix_tokens = len(tokenizer(prefix, add_special_tokens=True)["input_ids"])
        body_limit = min(self.max_tokens, 512 - prefix_tokens)
        if body_limit <= 0:
            raise ValueError("Legal hierarchy metadata alone exceeds the E5 512-token input limit")

        first = 0
        sub_index = 0
        while first < len(spans):
            last = min(first + body_limit, len(spans))
            start, end = spans[first][0], spans[last - 1][1]
            contextual_text = "\n".join(
                str(value).strip() for value in (*prefix_parts, text[start:end])
                if value and str(value).strip()
            )
            while last > first and len(tokenizer(
                f"passage: {contextual_text}", add_special_tokens=True
            )["input_ids"]) > 512:
                last -= 1
                end = spans[last - 1][1]
                contextual_text = "\n".join(
                    str(value).strip() for value in (*prefix_parts, text[start:end])
                    if value and str(value).strip()
                )
            if last == first:
                raise ValueError("Could not fit a token span into the E5 512-token limit")
            part = deepcopy(chunk)
            part.text = text[start:end]
            part.start_char = chunk.start_char + start
            part.end_char = chunk.start_char + end
            part.sub_chunk_index = sub_index
            part.chunk_id = self._generate_chunk_id(part)
            yield part
            if last == len(spans):
                break
            first = max(first + 1, last - self.overlap)
            sub_index += 1

    # ======================================================
    # Generate final chunk ID
    # ======================================================

    @staticmethod
    def _generate_chunk_id(
        chunk,
    ) -> str:
        """
        Generate a deterministic final chunk ID.

        The ID is based on:

        - document
        - article
        - clause
        - point
        - chunk position
        - sub chunk position
        - text content

        This prevents different chunks from accidentally
        sharing the same ID.
        """

        identity = "|".join(
            [
                str(chunk.document_id),

                str(
                    chunk.article_no
                    if chunk.article_no is not None
                    else ""
                ),

                str(
                    chunk.clause_no
                    if chunk.clause_no is not None
                    else ""
                ),

                str(
                    chunk.point_no
                    if chunk.point_no is not None
                    else ""
                ),

                str(chunk.chunk_index),

                str(chunk.sub_chunk_index),

                str(chunk.start_char),

                str(chunk.end_char),

                chunk.text,
            ]
        )

        digest = hashlib.blake2b(
            identity.encode(
                "utf-8"
            ),
            digest_size=16,
        ).hexdigest()

        return digest
