from researchguard.agents.base import BaseAgent
from researchguard.models import Finding
from researchguard.utils import find_references, find_reference_list_numbers

class CitationAgent(BaseAgent):
    name = "CitationAgent"

    def run(self, text, sections):
        findings = []
        cited = find_references(text)
        listed = find_reference_list_numbers(text)
        if cited and not listed:
            findings.append(Finding(self.name, "high", "正文存在引用编号，但未检测到参考文献列表", f"正文引用编号：{cited}", "建议在文末增加参考文献列表，并保证编号与正文引用一致。", "references"))
            return findings
        missing = [n for n in cited if n not in listed]
        unused = [n for n in listed if n not in cited]
        if missing:
            findings.append(Finding(self.name, "high", "引用编号与参考文献列表不一致", f"正文引用了 {missing}，但参考文献列表中未找到对应条目。", "补齐缺失参考文献，或修改正文引用编号。", "references"))
        if unused:
            findings.append(Finding(self.name, "low", "存在未被正文引用的参考文献", f"参考文献列表中 {unused} 未被正文引用。", "删除未使用条目，或在正文中补充对应引用。", "references"))
        if len(cited) < 3:
            findings.append(Finding(self.name, "medium", "引用数量偏少", f"检测到正文引用数量：{len(cited)}。", "建议增加与方法、数据集、实验指标相关的权威引用。", "references"))
        return findings
