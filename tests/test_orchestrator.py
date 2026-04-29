from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from researchguard.orchestrator import ResearchGuardOrchestrator

def test_orchestrator_runs_sample_document():
    result = ResearchGuardOrchestrator().run(ROOT / "data" / "sample_thesis.md")
    assert result.document_name == "sample_thesis.md"
    assert len(result.findings) > 0
    assert len(result.defense_questions) > 0
