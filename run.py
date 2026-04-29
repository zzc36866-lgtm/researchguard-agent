from __future__ import annotations
import argparse, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from researchguard.orchestrator import ResearchGuardOrchestrator
from researchguard.report_writer import ReportWriter

def main():
    parser = argparse.ArgumentParser(description="ResearchGuard Agent CLI")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", default="outputs")
    parser.add_argument("--html", action="store_true")
    args = parser.parse_args()

    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)

    print("[INFO] Starting ResearchGuard Agent workflow")
    print(f"[INFO] Input document: {args.input}")
    print("[INFO] Running multi-agent review pipeline")

    result = ResearchGuardOrchestrator().run(Path(args.input))
    writer = ReportWriter(out)
    writer.write_markdown_report(result)
    writer.write_revision_plan(result)
    writer.write_defense_qa(result)
    writer.write_trace(result)
    if args.html:
        writer.write_html_report(result)

    print(f"[INFO] Document sections detected: {len(result.sections)}")
    print(f"[INFO] Findings generated: {len(result.findings)}")
    print(f"[INFO] Defense questions generated: {len(result.defense_questions)}")
    print(f"[DONE] audit_report.md exported to {out / 'audit_report.md'}")
    if args.html:
        print(f"[DONE] audit_report.html exported to {out / 'audit_report.html'}")
    print(f"[DONE] revision_plan.md exported to {out / 'revision_plan.md'}")
    print(f"[DONE] defense_qa.md exported to {out / 'defense_qa.md'}")
    print("[DONE] ResearchGuard Agent completed successfully")

if __name__ == "__main__":
    main()
