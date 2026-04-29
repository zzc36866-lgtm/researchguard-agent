from dataclasses import dataclass, asdict
from typing import List, Dict, Any

@dataclass
class Finding:
    agent: str
    severity: str
    title: str
    evidence: str
    suggestion: str
    location: str = "document"

@dataclass
class DefenseQuestion:
    question: str
    answer_hint: str
    related_finding: str

@dataclass
class ReviewResult:
    document_name: str
    word_count: int
    sections: List[str]
    findings: List[Finding]
    defense_questions: List[DefenseQuestion]
    trace: List[Dict[str, Any]]

    def to_dict(self):
        return {
            "document_name": self.document_name,
            "word_count": self.word_count,
            "sections": self.sections,
            "findings": [asdict(f) for f in self.findings],
            "defense_questions": [asdict(q) for q in self.defense_questions],
            "trace": self.trace,
        }
