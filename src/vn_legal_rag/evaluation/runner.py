from __future__ import annotations

import json
import statistics
from pathlib import Path
from typing import Any

from .metrics import generation_metrics, llm_judge_metrics, retrieval_metrics


def evaluate_records(pipeline: Any, records: list[dict], judge_llm: Any = None) -> list[dict]:
    """Run labeled/unlabeled cases through the full pipeline and score available labels."""
    outputs = []
    for record in records:
        result = pipeline.run(record["query"])
        context_ids = [chunk.chunk_id for chunk in result.final_context.iter_chunks()]
        retrieved_ids = result.retrieved_chunk_ids or []
        gold = record.get("relevant_chunks", [])
        is_labeled = record.get("label_status", "labeled") == "labeled" and bool(gold)
        answer = result.answer
        generations = generation_metrics(
            answer=answer.answer,
            citations=[citation.model_dump() for citation in answer.citations],
            context_chunk_ids=context_ids,
            context_text=result.final_context.rendered_text,
            insufficient_evidence=answer.insufficient_evidence,
            expected_insufficient=record.get("expected_insufficient"),
            reference_answer=record.get("reference_answer"),
        )
        if judge_llm is not None:
            judge_metrics = llm_judge_metrics(
                judge_llm,
                query=record["query"],
                answer=answer.answer,
                context_text=result.final_context.rendered_text,
                expected_insufficient=record.get("expected_insufficient"),
            )
            generations.update({f"llm_judge_{key}": value for key, value in judge_metrics.items()})
        outputs.append({
            "id": record.get("id"),
            "category": record.get("category"),
            "labeled_for_retrieval": is_labeled,
            "retrieval": retrieval_metrics(retrieved_ids, gold) if is_labeled else None,
            "generation": generations,
            "latency_ms": result.latency_ms,
            "token_usage": result.token_usage,
        })
    return outputs


def load_jsonl(path: str | Path) -> list[dict]:
    records = []
    with Path(path).open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSONL at {path}:{line_number}") from exc
    return records


def write_jsonl(path: str | Path, records: list[dict]) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as stream:
        for record in records:
            stream.write(json.dumps(record, ensure_ascii=False) + "\n")


def summarize_records(records: list[dict]) -> dict:
    """Aggregate available labeled metrics without treating missing labels as zero."""
    retrieval_keys = sorted({
        key for record in records for key, value in (record.get("retrieval") or {}).items()
        if value is not None
    })
    generation_keys = sorted({
        key for record in records for key, value in record.get("generation", {}).items()
        if value is not None
    })
    average = lambda values: round(statistics.mean(values), 4) if values else None
    return {
        "records": len(records),
        "retrieval_labeled_records": sum(bool(record.get("labeled_for_retrieval")) for record in records),
        "retrieval": {
            key: average([record["retrieval"][key] for record in records
                          if record.get("retrieval") and record["retrieval"].get(key) is not None])
            for key in retrieval_keys
        },
        "generation_proxies": {
            key: average([record["generation"][key] for record in records
                          if record.get("generation", {}).get(key) is not None])
            for key in generation_keys
        },
        "mean_latency_ms": {
            key: average([record["latency_ms"][key] for record in records
                          if record.get("latency_ms") and record["latency_ms"].get(key) is not None])
            for key in sorted({key for record in records for key in (record.get("latency_ms") or {})})
        },
    }
