from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from researchguard.agents.structure_agent import StructureAgent
from researchguard.agents.citation_agent import CitationAgent

def test_structure_agent_detects_missing_conclusion():
    findings = StructureAgent().run("# 标题\n\n## 摘要\n内容\n\n## 引言\n内容", ["标题", "摘要", "引言"])
    assert any("结论" in f.title for f in findings)

def test_citation_agent_detects_unused_reference():
    findings = CitationAgent().run("正文引用[1]\n\n## 参考文献\n\n[1] A\n[2] B", ["参考文献"])
    assert any("未被正文引用" in f.title for f in findings)
