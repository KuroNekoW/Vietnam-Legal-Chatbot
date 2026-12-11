from __future__ import annotations

import json
import sqlite3
import threading
from pathlib import Path
from typing import Iterable


class ChunkStore:
    """
    Persistent storage cho chunk text và metadata đầy đủ.

    Qdrant:
        vector + metadata nhỏ

    ChunkStore:
        text + metadata đầy đủ

    SQLite được sử dụng để lookup chunk theo chunk_id
    mà không phải scan toàn bộ chunks.jsonl mỗi query.
    """

    def __init__(
        self,
        database_path: str | Path,
    ):
        self.database_path = Path(database_path)

        self.database_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        self._lock = threading.RLock()

        self.connection = sqlite3.connect(
            str(self.database_path),
            check_same_thread=False,
        )

        with self._lock:
            self.connection.execute(
                """
                PRAGMA journal_mode=WAL
                """
            )

            self.connection.execute(
                """
                PRAGMA synchronous=NORMAL
                """
            )

            self.connection.execute(
                """
                PRAGMA temp_store=MEMORY
                """
            )

            self._create_table()
            self._create_search_index()

    # ==========================================================
    # Database
    # ==========================================================

    def _create_table(self):

        self.connection.execute(
            """
            CREATE TABLE IF NOT EXISTS chunks (

                chunk_id TEXT PRIMARY KEY,

                document_id INTEGER,

                article TEXT,
                article_no INTEGER,

                clause TEXT,
                clause_no INTEGER,

                point TEXT,
                point_no TEXT,

                chunk_index INTEGER,
                sub_chunk_index INTEGER,

                start_char INTEGER,
                end_char INTEGER,

                title TEXT,

                legal_type TEXT,
                legal_sectors TEXT,

                issuing_authority TEXT,
                issuance_date TEXT,
                effective_date TEXT,
                expiry_date TEXT,
                legal_status TEXT,

                url TEXT,
                signers TEXT,

                text TEXT
            )
            """
        )

        self.connection.commit()

        existing = {
            row[1] for row in self.connection.execute("PRAGMA table_info(chunks)")
        }
        for name in ("effective_date", "expiry_date", "legal_status"):
            if name not in existing:
                self.connection.execute(f"ALTER TABLE chunks ADD COLUMN {name} TEXT")
        self.connection.commit()

    def _create_search_index(self):
        """Create a SQLite FTS5 index for BM25 lexical retrieval."""
        try:
            self.connection.execute(
                "CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5("
                "chunk_id UNINDEXED, title, article, text, tokenize='unicode61')"
            )
            self.connection.execute(
                """CREATE TRIGGER IF NOT EXISTS chunks_fts_insert AFTER INSERT ON chunks BEGIN
                    INSERT INTO chunks_fts(chunk_id, title, article, text)
                    VALUES (new.chunk_id, coalesce(new.title, ''), coalesce(new.article, ''), coalesce(new.text, ''));
                END"""
            )
            self.connection.execute(
                """CREATE TRIGGER IF NOT EXISTS chunks_fts_delete AFTER DELETE ON chunks BEGIN
                    DELETE FROM chunks_fts WHERE chunk_id = old.chunk_id;
                END"""
            )
            count = self.connection.execute("SELECT COUNT(*) FROM chunks_fts").fetchone()[0]
            if count == 0:
                self.connection.execute(
                    "INSERT INTO chunks_fts(chunk_id, title, article, text) "
                    "SELECT chunk_id, coalesce(title, ''), coalesce(article, ''), coalesce(text, '') FROM chunks"
                )
            self.connection.commit()
        except sqlite3.OperationalError as exc:
            if "fts5" not in str(exc).lower():
                raise
            self.connection.execute("CREATE TABLE IF NOT EXISTS chunks_fts_unavailable (marker INTEGER)")

    def search_bm25(
        self, query: str, limit: int = 30, metadata_filters: dict | None = None
    ) -> list[tuple[str, float]]:
        """Return chunk IDs ranked by SQLite FTS5 BM25."""
        import re
        terms = re.findall(r"[\wÀ-ỹ]+", query, flags=re.UNICODE)
        if not terms or limit <= 0:
            return []
        match = " OR ".join('"' + term.replace('"', '""') + '"' for term in terms)
        allowed_filters = {"legal_type", "legal_sectors", "legal_status"}
        filters = metadata_filters or {}
        unknown = set(filters) - allowed_filters
        if unknown:
            raise ValueError(f"Unsupported BM25 metadata filters: {sorted(unknown)}")
        where = ["chunks_fts MATCH ?"]
        params: list[object] = [match]
        for field, value in filters.items():
            values = value if isinstance(value, (list, tuple, set)) else [value]
            values = [str(item).strip() for item in values if str(item).strip()]
            if values:
                where.append(f"chunks.{field} IN ({','.join('?' for _ in values)})")
                params.extend(values)
        params.append(limit)
        with self._lock:
            try:
                rows = self.connection.execute(
                    "SELECT chunks_fts.chunk_id, bm25(chunks_fts, 0.0, 1.0, 2.0, 1.0) AS rank "
                    "FROM chunks_fts JOIN chunks ON chunks.chunk_id = chunks_fts.chunk_id WHERE "
                    + " AND ".join(where) + " ORDER BY rank LIMIT ?",
                    params,
                ).fetchall()
            except sqlite3.OperationalError:
                return []
        return [(row[0], float(row[1])) for row in rows]

    def get_adjacent(self, chunk_id: str, metadata_filters: dict | None = None) -> list[dict]:
        """Fetch nearby chunks in the same document and article."""
        with self._lock:
            row = self.connection.execute(
                "SELECT document_id, article_no, chunk_index FROM chunks WHERE chunk_id = ?",
                (chunk_id,),
            ).fetchone()
            if not row:
                return []
            document_id, article_no, chunk_index = row
            filters = metadata_filters or {}
            allowed = {"legal_type", "legal_sectors", "legal_status"}
            unknown = set(filters) - allowed
            if unknown:
                raise ValueError(f"Unsupported adjacent metadata filters: {sorted(unknown)}")
            clauses = [
                "document_id = ?", "article_no IS ?",
                "chunk_index BETWEEN ? AND ?", "chunk_id != ?",
            ]
            params: list[object] = [document_id, article_no,
                                    max(0, (chunk_index or 0) - 1),
                                    (chunk_index or 0) + 1, chunk_id]
            for field, value in filters.items():
                values = value if isinstance(value, (list, tuple, set)) else [value]
                values = [str(item).strip() for item in values if str(item).strip()]
                if values:
                    clauses.append(f"{field} IN ({','.join('?' for _ in values)})")
                    params.extend(values)
            rows = self.connection.execute(
                "SELECT chunk_id FROM chunks WHERE " + " AND ".join(clauses)
                + " ORDER BY chunk_index LIMIT 8", params,
            ).fetchall()
        return list(self.get_many(item[0] for item in rows).values())

    # ==========================================================
    # Build database
    # ==========================================================

    def build_from_jsonl(
        self,
        jsonl_path: str | Path,
        batch_size: int = 5000,
        total: int | None = None,
    ):
        """
        Build SQLite chunk store từ chunks.jsonl.

        Parameters
        ----------
        jsonl_path:
            Đường dẫn tới chunks.jsonl.

        batch_size:
            Số chunk xử lý trong một transaction.

        total:
            Tổng số dòng/chunk trong JSONL.
            Dùng cho tqdm progress bar.
        """

        jsonl_path = Path(jsonl_path)

        batch = []

        from tqdm import tqdm

        progress = tqdm(
            total=total,
            desc="Building SQLite",
            unit="chunk",
            dynamic_ncols=True,
            colour="green",
        )

        try:

            with jsonl_path.open(
                "r",
                encoding="utf-8",
            ) as file:

                for line in file:

                    line = line.strip()

                    if not line:
                        continue

                    chunk = json.loads(line)

                    batch.append(chunk)

                    if len(batch) >= batch_size:

                        self._insert_batch(
                            batch
                        )

                        progress.update(
                            len(batch)
                        )

                        batch.clear()

                # --------------------------------------------
                # Remaining batch
                # --------------------------------------------

                if batch:

                    self._insert_batch(
                        batch
                    )

                    progress.update(
                        len(batch)
                    )

                    batch.clear()

        finally:

            progress.close()

    def _insert_batch(
        self,
        chunks,
    ):

        rows = [

            (
                chunk["chunk_id"],
                chunk.get("document_id"),

                chunk.get("article"),
                chunk.get("article_no"),

                chunk.get("clause"),
                chunk.get("clause_no"),

                chunk.get("point"),
                chunk.get("point_no"),

                chunk.get("chunk_index"),
                chunk.get("sub_chunk_index", 0),

                chunk.get("start_char"),
                chunk.get("end_char"),

                chunk.get("title"),

                chunk.get("legal_type"),
                chunk.get("legal_sectors"),

                chunk.get("issuing_authority"),
                chunk.get("issuance_date"),
                chunk.get("effective_date"),
                chunk.get("expiry_date"),
                chunk.get("legal_status"),

                chunk.get("url"),
                chunk.get("signers"),

                chunk.get("text"),
            )

            for chunk in chunks
        ]

        with self._lock:
            try:
                self.connection.executemany(
                    "DELETE FROM chunks_fts WHERE chunk_id = ?",
                    [(row[0],) for row in rows],
                )
            except sqlite3.OperationalError:
                pass
            self.connection.executemany(
                """
                INSERT OR REPLACE INTO chunks (

                    chunk_id,
                    document_id,

                    article,
                    article_no,

                    clause,
                    clause_no,

                    point,
                    point_no,

                    chunk_index,
                    sub_chunk_index,

                    start_char,
                    end_char,

                    title,

                    legal_type,
                    legal_sectors,

                    issuing_authority,
                    issuance_date,
                    effective_date,
                    expiry_date,
                    legal_status,

                    url,
                    signers,

                    text

                )

                VALUES (
                    ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                    ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                    ?, ?, ?
                )
                """,
                rows,
            )

            self.connection.commit()

    # ==========================================================
    # Lookup
    # ==========================================================

    def get(
        self,
        chunk_id: str,
    ) -> dict | None:

        with self._lock:
            cursor = self.connection.execute(
                """
                SELECT
                    chunk_id,
                    document_id,

                    article,
                    article_no,

                    clause,
                    clause_no,

                    point,
                    point_no,

                    chunk_index,
                    sub_chunk_index,

                    start_char,
                    end_char,

                    title,

                    legal_type,
                    legal_sectors,

                    issuing_authority,
                    issuance_date,
                    effective_date,
                    expiry_date,
                    legal_status,

                    url,
                    signers,

                    text

                FROM chunks

                WHERE chunk_id = ?
                """,
                (chunk_id,),
            )

            row = cursor.fetchone()

        if row is None:
            return None

        columns = [
            "chunk_id",
            "document_id",

            "article",
            "article_no",

            "clause",
            "clause_no",

            "point",
            "point_no",

            "chunk_index",
            "sub_chunk_index",

            "start_char",
            "end_char",

            "title",

            "legal_type",
            "legal_sectors",

            "issuing_authority",
            "issuance_date",
            "effective_date",
            "expiry_date",
            "legal_status",

            "url",
            "signers",

            "text",
        ]

        return dict(
            zip(columns, row)
        )

    def get_many(
        self,
        chunk_ids: Iterable[str],
    ) -> dict[str, dict]:

        chunk_ids = list(chunk_ids)

        if not chunk_ids:
            return {}

        result = {}

        # SQLite có giới hạn số parameter tùy version.
        # Chia nhỏ để an toàn.

        batch_size = 500

        columns = [
            "chunk_id",
            "document_id",

            "article",
            "article_no",

            "clause",
            "clause_no",

            "point",
            "point_no",

            "chunk_index",
            "sub_chunk_index",

            "start_char",
            "end_char",

            "title",

            "legal_type",
            "legal_sectors",

            "issuing_authority",
            "issuance_date",
            "effective_date",
            "expiry_date",
            "legal_status",

            "url",
            "signers",

            "text",
        ]

        for start in range(
            0,
            len(chunk_ids),
            batch_size,
        ):

            batch = chunk_ids[
                start:start + batch_size
            ]

            placeholders = ",".join(
                "?"
                for _ in batch
            )

            with self._lock:
                cursor = self.connection.execute(
                    f"""
                    SELECT
                        chunk_id,
                        document_id,

                        article,
                        article_no,

                        clause,
                        clause_no,

                        point,
                        point_no,

                        chunk_index,
                        sub_chunk_index,

                        start_char,
                        end_char,

                        title,

                        legal_type,
                        legal_sectors,

                        issuing_authority,
                        issuance_date,
                        effective_date,
                        expiry_date,
                        legal_status,

                        url,
                        signers,

                        text

                    FROM chunks

                    WHERE chunk_id IN ({placeholders})
                    """,
                    batch,
                )

                rows = cursor.fetchall()

            for row in rows:

                record = dict(
                    zip(
                        columns,
                        row,
                    )
                )

                result[
                    record["chunk_id"]
                ] = record

        return result

    # ==========================================================
    # Statistics
    # ==========================================================

    @property
    def count(self) -> int:

        with self._lock:
            return self.connection.execute(
                """
                SELECT COUNT(*)
                FROM chunks
                """
            ).fetchone()[0]

    # ==========================================================
    # Close
    # ==========================================================

    def close(self):

        with self._lock:
            self.connection.close()

    def __enter__(self):

        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):

        self.close()
