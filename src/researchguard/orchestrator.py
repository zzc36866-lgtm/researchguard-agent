from time import perf_counter
from researchguard.agents.structure_agent import StructureAgent
from researchguard.agents.citation_agent import CitationAgent
from researchguard.agents.evidence_agent import EvidenceAgent
from researchguard.agents.style_agent import StyleAgent
from researchguard.agents.defense_agent import DefenseAgent
from researchguard.models import ReviewResult
from researchguard.utils import read_text, split_sections, count_words

class ResearchGuardOrchestrator:
    def __init__(self):
        self.review_agents = [StructureAgent(), CitationAgent(), EvidenceAgent(), StyleAgent()]
        self.defense_agent = DefenseAgent()

    def run(self, input_path):
        started = perf_counter()
        text = read_text(input_path)
        sections = split_sections(text)
        findings = []
        trace = []
        for agent in self.review_agents:
            t = perf_counter()
            fs = agent.run(text, sections)
            findings.extend(fs)
            trace.append({"agent": agent.name, "findings": len(fs), "elapsed_seconds": round(perf_counter() - t, 4), "status": "completed"})
        t = perf_counter()
        questions = self.defense_agent.run(findings)
        trace.append({"agent": self.defense_agent.name, "questions": len(questions), "elapsed_seconds": round(perf_counter() - t, 4), "status": "completed"})
        trace.append({"agent": "Orchestrator", "total_elapsed_seconds": round(perf_counter() - started, 4), "status": "completed"})
        return ReviewResult(input_path.name, count_words(text), sections, findings, questions, trace)
