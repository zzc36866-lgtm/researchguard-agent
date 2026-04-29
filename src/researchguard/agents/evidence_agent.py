from researchguard.agents.base import BaseAgent
from researchguard.models import Finding

class EvidenceAgent(BaseAgent):
    name = "EvidenceAgent"
    CLAIM_WORDS = ["显著", "明显", "大幅", "有效", "优秀", "较好", "提升"]
    EVIDENCE_WORDS = ["表", "图", "实验", "数据", "对比", "准确率", "召回率", "F1", "消融"]

    def run(self, text, sections):
        findings = []
        claim = sum(text.count(w) for w in self.CLAIM_WORDS)
        evidence = sum(text.count(w) for w in self.EVIDENCE_WORDS)
        if claim >= 4 and evidence < 5:
            findings.append(Finding(self.name, "high", "结论性表述较多，但证据支撑不足", f"检测到 {claim} 个强化结论词，但证据相关词仅 {evidence} 个。", "建议用数据表、图像结果、对比实验或消融实验支撑关键结论。", "analysis/result sections"))
        if "实验" in text and "对比" not in text:
            findings.append(Finding(self.name, "medium", "实验部分缺少对比说明", "检测到实验描述，但未检测到“对比”相关内容。", "建议加入基线方法或人工方法对比，说明方案优势。", "experiment section"))
        if "数据集" not in text and "样本" not in text:
            findings.append(Finding(self.name, "medium", "缺少数据来源或样本说明", "未检测到“数据集”或“样本”等描述。", "建议说明数据来源、样本规模、采集方式和标注规则。", "method/data section"))
        return findings
