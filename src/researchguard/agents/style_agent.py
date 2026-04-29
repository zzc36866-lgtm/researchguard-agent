import re
from researchguard.agents.base import BaseAgent
from researchguard.models import Finding

class StyleAgent(BaseAgent):
    name = "StyleAgent"
    VAGUE_WORDS = ["一定程度", "比较好", "较为理想", "相关内容", "各种问题", "很多方面"]

    def run(self, text, sections):
        findings = []
        vague = [w for w in self.VAGUE_WORDS if w in text]
        if vague:
            findings.append(Finding(self.name, "medium", "存在空泛或不够学术化的表达", "、".join(vague), "建议改为具体指标、具体对象或可验证描述。", "style"))
        long = [s.strip() for s in re.split(r"[。！？!?]", text) if len(s.strip()) > 90]
        if long:
            findings.append(Finding(self.name, "low", "存在较长句子，影响可读性", long[0][:120], "建议拆分长句，并用编号或列表表达复杂逻辑。", "style"))
        return findings
