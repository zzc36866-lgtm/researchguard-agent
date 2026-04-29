from researchguard.agents.base import BaseAgent
from researchguard.models import Finding

class StructureAgent(BaseAgent):
    name = "StructureAgent"
    REQUIRED = ["摘要", "引言", "方法", "实验", "结果", "结论", "参考文献"]

    def run(self, text, sections):
        findings = []
        joined = " / ".join(sections)
        for kw in self.REQUIRED:
            if kw not in joined and kw not in text:
                severity = "high" if kw in ["摘要", "结论", "参考文献"] else "medium"
                findings.append(Finding(self.name, severity, f"缺少关键结构：{kw}", f"当前章节列表中未检测到“{kw}”。", f"建议补充“{kw}”相关章节，保证文档结构完整。", "section headings"))
        if len(sections) < 5:
            findings.append(Finding(self.name, "medium", "章节数量偏少", f"仅检测到 {len(sections)} 个标题。", "建议拆分背景、方法、实现、实验、结论等内容，提升可读性。"))
        return findings
