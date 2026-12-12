from __future__ import annotations

import argparse
from pathlib import Path

from api.dependencies import get_pipeline
from vn_legal_rag.config import PROJECT_ROOT
from vn_legal_rag.evaluation.runner import evaluate_records, load_jsonl, summarize_records, write_jsonl


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate Vietnamese Legal RAG on JSONL cases")
    parser.add_argument("--input", type=Path, default=PROJECT_ROOT / "data/evaluation/retrieval_eval.jsonl")
    parser.add_argument("--output", type=Path, default=PROJECT_ROOT / "data/evaluation/results.jsonl")
    parser.add_argument("--llm-judge", action="store_true", help="Score faithfulness/completeness with the local LLM")
    args = parser.parse_args()
    pipeline = get_pipeline()
    judge_llm = pipeline.answer_generator.llm if args.llm_judge else None
    results = evaluate_records(pipeline, load_jsonl(args.input), judge_llm=judge_llm)
    write_jsonl(args.output, results)
    print(f"Evaluated {len(results)} records; results: {args.output}")
    print(summarize_records(results))


if __name__ == "__main__":
    main()
